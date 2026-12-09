//go:build windows

package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"syscall"
	"time"
	"unsafe"
)

const updateHandoffTimeout = 30 * time.Second

var (
	createEventW           = kernel32.NewProc("CreateEventW")
	openEventW             = kernel32.NewProc("OpenEventW")
	setEvent               = kernel32.NewProc("SetEvent")
	waitForMultipleObjects = kernel32.NewProc("WaitForMultipleObjects")
)

func windowsCode(err error) uint32 {
	var code syscall.Errno
	if errors.As(err, &code) {
		return uint32(code)
	}
	return 0
}

func createUpdateReadyEvent(sid string) (syscall.Handle, string, error) {
	name, err := newUpdateReadyName(sid)
	if err != nil {
		return 0, "", err
	}
	encoded, err := syscall.UTF16PtrFromString(name)
	if err != nil {
		return 0, "", err
	}
	// An unpredictable, per-user Local event needs no inherited handles. In
	// particular, the helper must not inherit the app marker or update locks.
	handle, _, callErr := createEventW.Call(0, 1, 0, uintptr(unsafe.Pointer(encoded)))
	if handle == 0 {
		return 0, "", fmt.Errorf("de updatebevestiging kon niet worden voorbereid (Windows-code %d)", windowsCode(callErr))
	}
	if errors.Is(callErr, syscall.ERROR_ALREADY_EXISTS) {
		_ = syscall.CloseHandle(syscall.Handle(handle))
		return 0, "", errors.New("de updatebevestiging bestaat al; start de update opnieuw")
	}
	return syscall.Handle(handle), name, nil
}

func openUpdateReadyEvent(name, sid string) (syscall.Handle, error) {
	if err := validateUpdateReadyName(name, sid); err != nil {
		return 0, err
	}
	encoded, err := syscall.UTF16PtrFromString(name)
	if err != nil {
		return 0, err
	}
	handle, _, callErr := openEventW.Call(0x0002 /* EVENT_MODIFY_STATE */, 0, uintptr(unsafe.Pointer(encoded)))
	if handle == 0 {
		return 0, fmt.Errorf("de updatebevestiging is niet beschikbaar; start bijwerken opnieuw vanuit de app (Windows-code %d)", windowsCode(callErr))
	}
	return syscall.Handle(handle), nil
}

func signalUpdateReady(handle syscall.Handle) error {
	ok, _, callErr := setEvent.Call(uintptr(handle))
	if ok == 0 {
		return fmt.Errorf("de updateoverdracht kon niet worden bevestigd (Windows-code %d)", windowsCode(callErr))
	}
	return nil
}

func waitForUpdateReady(ready syscall.Handle, helper *os.Process, deadline time.Time) error {
	handle, err := syscall.OpenProcess(synchronize, false, uint32(helper.Pid))
	if err != nil {
		return fmt.Errorf("de updatehulp kon niet worden gevolgd (Windows-code %d)", windowsCode(err))
	}
	defer syscall.CloseHandle(handle)
	remaining := time.Until(deadline)
	if remaining <= 0 {
		return errors.New("de updatehulp bevestigde niet op tijd; open de app en probeer opnieuw")
	}
	handles := [...]syscall.Handle{ready, handle}
	status, _, callErr := waitForMultipleObjects.Call(uintptr(len(handles)),
		uintptr(unsafe.Pointer(&handles[0])), 0, uintptr(remaining.Milliseconds()))
	switch uint32(status) {
	case syscall.WAIT_OBJECT_0:
		// A ready helper must still be waiting for this launcher to exit.
		state, waitErr := syscall.WaitForSingleObject(handle, 0)
		if waitErr != nil || state != syscall.WAIT_TIMEOUT {
			return errors.New("de updatehulp stopte tijdens de overdracht; open de app en probeer opnieuw")
		}
		return nil
	case syscall.WAIT_OBJECT_0 + 1:
		return errors.New("de updatehulp stopte vóór de bevestiging; open de app en probeer opnieuw")
	case syscall.WAIT_TIMEOUT:
		return errors.New("de updatehulp bevestigde niet op tijd; open de app en probeer opnieuw")
	default:
		return fmt.Errorf("de updatebevestiging kon niet worden gecontroleerd (Windows-code %d)", windowsCode(callErr))
	}
}

func stopUnconfirmedUpdateHelper(command *exec.Cmd) {
	// Only call while this launcher is still alive and still owns the app
	// marker. Its own helper cannot have reached installer execution: that
	// requires this exact parent process to terminate first.
	_ = command.Process.Kill()
	_ = command.Wait()
}
