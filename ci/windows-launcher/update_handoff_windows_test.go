//go:build windows

package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"strconv"
	"strings"
	"syscall"
	"testing"
	"time"
	"unsafe"
)

const handoffTestPrefix = "WEBSHADE_HANDOFF_TEST_"

func handoffTestCommand(mode string, extra ...string) *exec.Cmd {
	executable, err := os.Executable()
	if err != nil {
		panic(err)
	}
	command := exec.Command(executable, "-test.run=^TestUpdateHandoffChild$")
	for _, value := range nodeEnvironment(os.Environ()) {
		if !strings.HasPrefix(strings.ToUpper(value), handoffTestPrefix) {
			command.Env = append(command.Env, value)
		}
	}
	command.Env = append(command.Env, handoffTestPrefix+"MODE="+mode)
	command.Env = append(command.Env, extra...)
	command.SysProcAttr = &syscall.SysProcAttr{HideWindow: true, CreationFlags: createNoWindow, NoInheritHandles: true}
	return command
}

func handoffTestEvent(t *testing.T) (string, syscall.Handle, string) {
	t.Helper()
	sid, err := currentUserSID()
	if err != nil {
		t.Fatal(err)
	}
	handle, name, err := createUpdateReadyEvent(sid)
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(func() { _ = syscall.CloseHandle(handle) })
	return sid, handle, name
}

func handoffTestParkedChild(t *testing.T) (*exec.Cmd, syscall.Handle) {
	t.Helper()
	_, gate, name := handoffTestEvent(t)
	command := handoffTestCommand("park", handoffTestPrefix+"GATE="+name)
	if err := command.Start(); err != nil {
		t.Fatal(err)
	}
	t.Cleanup(func() {
		if command.ProcessState == nil {
			stopUnconfirmedUpdateHelper(command)
		}
	})
	return command, gate
}

func TestWindowsLegacyQueryBeforeWaitOnExitedProcess(t *testing.T) {
	command, gate := handoffTestParkedChild(t)
	pid := command.Process.Pid
	handle, err := syscall.OpenProcess(synchronize|0x1000, false, uint32(pid))
	if err != nil {
		t.Fatal(err)
	}
	defer syscall.CloseHandle(handle)
	if err := signalUpdateReady(gate); err != nil {
		t.Fatal(err)
	}
	if err := command.Wait(); err != nil {
		t.Fatal(err)
	}
	state, err := syscall.WaitForSingleObject(handle, 0)
	if err != nil || state != syscall.WAIT_OBJECT_0 {
		t.Fatal("controlled child has not exited")
	}
	// Retain the process object exactly as another Windows observer can. The
	// old updater opened that object and queried its Win32 image before asking
	// whether it had exited. Exercise that old branch using real Windows APIs.
	buffer := make([]uint16, 32768)
	length := uint32(len(buffer))
	ok, _, queryErr := queryFullProcessImageNameW.Call(uintptr(handle), 0,
		uintptr(unsafe.Pointer(&buffer[0])), uintptr(unsafe.Pointer(&length)))
	legacyRejected := ok == 0 || !sameFilePath(syscall.UTF16ToString(buffer[:length]), command.Path)
	t.Logf("legacy Win32 image query after confirmed exit: success=%t, Windows-code=%d, rejected=%t", ok != 0, windowsCode(queryErr), legacyRejected)
	if !legacyRejected {
		t.Fatal("the legacy query-after-exit failure did not reproduce on this Windows version")
	}
	// The new protocol never claims an exited process is a live authenticated
	// sender and never signals ready for an expired transfer.
	sid, ready, name := handoffTestEvent(t)
	t.Setenv(updateReadyEnvironment, name)
	t.Setenv("WEBSHADE_UPDATE_PARENT_PID", strconv.Itoa(pid))
	err = waitForOldLauncher(updateLocations{InstalledApp: command.Path}, sid, time.Now().Add(time.Second))
	if err == nil || !strings.Contains(err.Error(), "al afgesloten vóór") {
		t.Fatalf("expired transfer was not distinguished: %v", err)
	}
	state, err = syscall.WaitForSingleObject(ready, 0)
	if err != nil || state != syscall.WAIT_TIMEOUT {
		t.Fatal("an exited sender was acknowledged")
	}
}

func TestWindowsHandoffRejectsInvalidSignalAndWrongOrigin(t *testing.T) {
	command, _ := handoffTestParkedChild(t)
	sid, ready, name := handoffTestEvent(t)
	missing, err := newUpdateReadyName(sid)
	if err != nil {
		t.Fatal(err)
	}
	cases := []struct{ label, event, pid, path string }{
		{"missing signal", "", strconv.Itoa(command.Process.Pid), command.Path},
		{"invalid signal", "not-an-update-event", strconv.Itoa(command.Process.Pid), command.Path},
		{"nonexistent signal", missing, strconv.Itoa(command.Process.Pid), command.Path},
		{"missing parent", name, "", command.Path},
		{"own process", name, strconv.Itoa(os.Getpid()), command.Path},
		{"wrong origin", name, strconv.Itoa(command.Process.Pid), filepath.Join(t.TempDir(), "different.exe")},
	}
	for _, test := range cases {
		t.Run(test.label, func(t *testing.T) {
			t.Setenv(updateReadyEnvironment, test.event)
			t.Setenv("WEBSHADE_UPDATE_PARENT_PID", test.pid)
			err := waitForOldLauncher(updateLocations{InstalledApp: test.path}, sid, time.Now().Add(time.Second))
			if err == nil {
				t.Fatal("unconfirmed or unrelated transfer accepted")
			}
			state, waitErr := syscall.WaitForSingleObject(ready, 0)
			if waitErr != nil || state != syscall.WAIT_TIMEOUT {
				t.Fatal("invalid transfer signaled ready")
			}
		})
	}
}

func TestWindowsHandoffReadyWaitStopsOnHelperExitOrTimeout(t *testing.T) {
	t.Run("helper exit", func(t *testing.T) {
		_, ready, _ := handoffTestEvent(t)
		command := handoffTestCommand("exit")
		if err := command.Start(); err != nil {
			t.Fatal(err)
		}
		start := time.Now()
		err := waitForUpdateReady(ready, command.Process, time.Now().Add(5*time.Second))
		stopUnconfirmedUpdateHelper(command)
		if err == nil || !strings.Contains(err.Error(), "stopte vóór") || time.Since(start) >= 5*time.Second {
			t.Fatalf("early helper exit was not detected promptly: %v", err)
		}
	})
	t.Run("timeout", func(t *testing.T) {
		command, _ := handoffTestParkedChild(t)
		_, ready, _ := handoffTestEvent(t)
		start := time.Now()
		err := waitForUpdateReady(ready, command.Process, time.Now().Add(100*time.Millisecond))
		stopUnconfirmedUpdateHelper(command)
		if err == nil || !strings.Contains(err.Error(), "niet op tijd") || time.Since(start) > 3*time.Second {
			t.Fatalf("unconfirmed helper was not stopped within the bound: %v", err)
		}
		if command.ProcessState == nil || !command.ProcessState.Exited() {
			t.Fatal("timed-out helper was not reaped")
		}
	})
}

func TestWindowsHandoffKeepsParentAliveUntilIdentityIsConfirmed(t *testing.T) {
	_, done, doneName := handoffTestEvent(t)
	result := filepath.Join(t.TempDir(), "handoff-result.txt")
	command := handoffTestCommand("parent", handoffTestPrefix+"RESULT="+result, handoffTestPrefix+"DONE="+doneName)
	if err := command.Run(); err != nil {
		data, _ := os.ReadFile(result)
		t.Fatalf("handoff parent failed: %v; %s", err, data)
	}
	state, err := syscall.WaitForSingleObject(done, 10000)
	data, readErr := os.ReadFile(result)
	if err != nil || state != syscall.WAIT_OBJECT_0 || readErr != nil || string(data) != "authenticated parent exited after ready" {
		t.Fatalf("helper did not finish its authenticated parent wait: state=%d wait=%v read=%v result=%s", state, err, readErr, data)
	}
	t.Log("real parent/helper handshake passed; helper authenticated a live parent and then observed that same process exit")
}

func TestUpdateHandoffChild(t *testing.T) {
	mode := os.Getenv(handoffTestPrefix + "MODE")
	if mode == "" {
		return
	}
	err := runUpdateHandoffTestChild(mode)
	if err != nil {
		if path := os.Getenv(handoffTestPrefix + "RESULT"); path != "" {
			_ = os.WriteFile(path, []byte(err.Error()), 0600)
		}
		os.Exit(1)
	}
	os.Exit(0)
}

func runUpdateHandoffTestChild(mode string) error {
	sid, err := currentUserSID()
	if err != nil {
		return err
	}
	switch mode {
	case "exit":
		return nil
	case "park":
		encoded, err := syscall.UTF16PtrFromString(os.Getenv(handoffTestPrefix + "GATE"))
		if err != nil {
			return err
		}
		handle, _, callErr := openEventW.Call(synchronize, 0, uintptr(unsafe.Pointer(encoded)))
		if handle == 0 {
			return callErr
		}
		defer syscall.CloseHandle(syscall.Handle(handle))
		state, err := syscall.WaitForSingleObject(syscall.Handle(handle), 15000)
		if err != nil || state != syscall.WAIT_OBJECT_0 {
			return fmt.Errorf("test gate wait failed: %v, %d", err, state)
		}
		return nil
	case "parent":
		ready, name, err := createUpdateReadyEvent(sid)
		if err != nil {
			return err
		}
		defer syscall.CloseHandle(ready)
		command := handoffTestCommand("helper", "WEBSHADE_UPDATE_PARENT_PID="+strconv.Itoa(os.Getpid()), updateReadyEnvironment+"="+name,
			handoffTestPrefix+"RESULT="+os.Getenv(handoffTestPrefix+"RESULT"), handoffTestPrefix+"DONE="+os.Getenv(handoffTestPrefix+"DONE"))
		if err := command.Start(); err != nil {
			return err
		}
		if err := waitForUpdateReady(ready, command.Process, time.Now().Add(10*time.Second)); err != nil {
			stopUnconfirmedUpdateHelper(command)
			return err
		}
		return command.Process.Release()
	case "helper":
		// Force the native parent to remain alive while this helper initializes.
		time.Sleep(150 * time.Millisecond)
		executable, err := os.Executable()
		if err != nil {
			return err
		}
		if err := waitForOldLauncher(updateLocations{InstalledApp: executable}, sid, time.Now().Add(10*time.Second)); err != nil {
			return err
		}
		if err := os.WriteFile(os.Getenv(handoffTestPrefix+"RESULT"), []byte("authenticated parent exited after ready"), 0600); err != nil {
			return err
		}
		done, err := openUpdateReadyEvent(os.Getenv(handoffTestPrefix+"DONE"), sid)
		if err != nil {
			return err
		}
		defer syscall.CloseHandle(done)
		return signalUpdateReady(done)
	default:
		return errors.New("unknown handoff test process")
	}
}
