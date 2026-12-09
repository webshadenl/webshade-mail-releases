//go:build windows

package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"syscall"
	"time"
	"unsafe"
)

const (
	createNoWindow   = 0x08000000
	synchronize      = 0x00100000
	messageBoxError  = 0x00000010
	messageBoxSetTop = 0x00010000
)

var (
	kernel32     = syscall.NewLazyDLL("kernel32.dll")
	createMutexW = kernel32.NewProc("CreateMutexW")
	openMutexW   = kernel32.NewProc("OpenMutexW")
	user32       = syscall.NewLazyDLL("user32.dll")
	messageBoxW  = user32.NewProc("MessageBoxW")
)

func currentUserSID() (string, error) {
	token, err := syscall.OpenCurrentProcessToken()
	if err != nil {
		return "", err
	}
	defer token.Close()
	user, err := token.GetTokenUser()
	if err != nil {
		return "", err
	}
	return user.User.Sid.String()
}

func acquireMarker(name string) (syscall.Handle, bool, error) {
	encoded, err := syscall.UTF16PtrFromString(name)
	if err != nil {
		return 0, false, err
	}
	attributes := syscall.SecurityAttributes{
		Length:        uint32(unsafe.Sizeof(syscall.SecurityAttributes{})),
		InheritHandle: 1,
	}
	// We only use the object's lifetime as an atomic presence marker. There
	// is no thread ownership, so Go may schedule on any OS thread safely.
	handle, _, callErr := createMutexW.Call(uintptr(unsafe.Pointer(&attributes)), 0, uintptr(unsafe.Pointer(encoded)))
	if handle == 0 {
		return 0, false, fmt.Errorf("de controle op een geopend mailprogramma is mislukt: %w", callErr)
	}
	return syscall.Handle(handle), errors.Is(callErr, syscall.ERROR_ALREADY_EXISTS), nil
}

func checkRunning(name string) (int, error) {
	encoded, err := syscall.UTF16PtrFromString(name)
	if err != nil {
		return checkFailed, err
	}
	handle, _, callErr := openMutexW.Call(synchronize, 0, uintptr(unsafe.Pointer(encoded)))
	if handle != 0 {
		_ = syscall.CloseHandle(syscall.Handle(handle))
		return checkActive, nil
	}
	if errors.Is(callErr, syscall.ERROR_FILE_NOT_FOUND) {
		return checkIdle, nil
	}
	return checkFailed, callErr
}

func showError(message string) {
	title, _ := syscall.UTF16PtrFromString("Webshade Mail")
	text, err := syscall.UTF16PtrFromString(message)
	if err != nil {
		text, _ = syscall.UTF16PtrFromString("Webshade Mail kon niet worden geopend. Installeer het programma opnieuw.")
	}
	_, _, _ = messageBoxW.Call(0, uintptr(unsafe.Pointer(text)), uintptr(unsafe.Pointer(title)), messageBoxError|messageBoxSetTop)
}

func start(marker syscall.Handle, duplicate bool) error {
	executable, err := os.Executable()
	if err != nil {
		return errors.New("de locatie van het programma kan niet worden bepaald")
	}
	root, node, entry, err := applicationPaths(executable)
	if err != nil {
		return err
	}
	for _, path := range []string{node, entry} {
		info, err := os.Stat(path)
		if err != nil || !info.Mode().IsRegular() {
			return fmt.Errorf("een programmaonderdeel ontbreekt (%s); installeer Webshade Mail opnieuw", filepath.Base(path))
		}
	}
	logFile, logPath, err := openLog(os.Getenv("LOCALAPPDATA"), !duplicate)
	if err != nil {
		return err
	}
	defer logFile.Close()
	action := "starten"
	args := []string{entry}
	if duplicate {
		action = "opnieuw openen"
		args = append(args, "--open-existing")
	}
	_, _ = fmt.Fprintf(logFile, "\n[%s] Webshade Mail %s: %s\n", time.Now().Format(time.RFC3339), buildVersion, action)
	command := exec.Command(node, args...)
	command.Dir = root
	command.Env = nodeEnvironment(os.Environ())
	command.Stdout = logFile
	command.Stderr = logFile
	command.SysProcAttr = &syscall.SysProcAttr{
		HideWindow:    true,
		CreationFlags: createNoWindow,
		// Keep the marker alive in the Node supervisor even if the native
		// launcher is unexpectedly closed. An installer then still refuses
		// to modify program files while the mail server is running.
		AdditionalInheritedHandles: []syscall.Handle{marker},
	}
	if err := command.Run(); err != nil {
		var processError *exec.ExitError
		if !duplicate && errors.As(err, &processError) && processError.ExitCode() == updateExitCode {
			_, _ = fmt.Fprintf(logFile, "[%s] De app is netjes afgesloten voor een aangevraagde update.\n", time.Now().Format(time.RFC3339))
			if err := handoffUpdate(); err != nil {
				_, _ = fmt.Fprintf(logFile, "[%s] De update kon niet worden gestart: %v\n", time.Now().Format(time.RFC3339), err)
				return err
			}
			return nil
		}
		_, _ = fmt.Fprintf(logFile, "[%s] Het lokale programma is gestopt: %v\n", time.Now().Format(time.RFC3339), err)
		return fmt.Errorf("het lokale mailprogramma kon niet worden geopend of is gestopt met een fout\n\nMeer informatie staat in:\n%s", logPath)
	}
	return nil
}

func run() int {
	mode, err := requestedMode(os.Args[1:])
	if err != nil {
		showError(err.Error())
		return 1
	}
	sid, err := currentUserSID()
	if err != nil {
		if mode == "start" || mode == "apply-update" {
			showError("Je Windows-gebruikersaccount kon niet worden gecontroleerd. Start het programma opnieuw.")
		}
		return checkFailed
	}
	name := mutexName(sid)
	if mode == "mutex-name" {
		if _, err := fmt.Fprint(os.Stdout, name); err != nil {
			return checkFailed
		}
		return 0
	}
	if mode == "check" {
		status, _ := checkRunning(name)
		return status
	}
	if mode == "apply-update" {
		if err := applyUpdate(sid); err != nil {
			showError("Webshade Mail kon de update niet afronden.\n\n" + err.Error())
			return 1
		}
		return 0
	}
	updateStatus, updateCheckErr := checkRunning(updaterMarkerName(sid))
	if updateCheckErr != nil || updateStatus == checkFailed {
		showError("Webshade Mail kan niet veilig controleren of er een update bezig is. Probeer het openen opnieuw nadat andere installaties zijn afgesloten.")
		return 1
	}
	if updateStatus != checkIdle {
		showError("Webshade Mail wordt bijgewerkt. Wacht tot de update klaar is; de app opent daarna vanzelf.\n\nEr is nu geen tweede mailproces gestart.")
		return 1
	}
	marker, duplicate, err := acquireMarker(name)
	if err != nil {
		showError(err.Error())
		return 1
	}
	releaseAppMarker := func() {
		if marker != 0 {
			_ = syscall.CloseHandle(marker)
			marker = 0
		}
	}
	defer releaseAppMarker()
	// Recheck after acquiring the app marker. A launcher paused before the
	// acquire could otherwise resume after an updater has begun replacing
	// files. Holding this handle also prevents a later installer from acquiring
	// its app guard while we proceed to Node.
	updateStatus, updateCheckErr = checkRunning(updaterMarkerName(sid))
	if updateCheckErr != nil || updateStatus == checkFailed {
		releaseAppMarker()
		showError("Webshade Mail kan niet veilig controleren of er een update bezig is. Probeer het openen opnieuw nadat andere installaties zijn afgesloten.")
		return 1
	}
	if updateStatus != checkIdle {
		releaseAppMarker()
		showError("Webshade Mail wordt bijgewerkt. Wacht tot de update klaar is; de app opent daarna vanzelf.\n\nEr is nu geen tweede mailproces gestart.")
		return 1
	}
	if err := start(marker, duplicate); err != nil {
		showError("Webshade Mail kon niet worden geopend.\n\n" + err.Error())
		return 1
	}
	return 0
}

func main() {
	os.Exit(run())
}
