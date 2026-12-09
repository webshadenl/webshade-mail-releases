//go:build windows

package main

import (
	"errors"
	"fmt"
	"os"
	"os/exec"
	"strconv"
	"strings"
	"syscall"
	"time"
	"unsafe"
)

var queryFullProcessImageNameW = kernel32.NewProc("QueryFullProcessImageNameW")

func updaterMarkerName(sid string) string {
	return strings.Replace(mutexName(sid), ".Desktop.", ".Updater.", 1)
}

func handoffUpdate() error {
	locations, err := locationsForUpdate(os.Getenv("LOCALAPPDATA"), buildVersion)
	if err != nil {
		return err
	}
	sid, err := currentUserSID()
	if err != nil {
		return err
	}
	if status, err := checkRunning(updaterMarkerName(sid)); err != nil || status != checkIdle {
		return errors.New("er is al een update bezig; wacht tot die is afgerond")
	}
	update, err := verifyPendingUpdate(locations, buildVersion, time.Now())
	if err != nil {
		return err
	}
	defer update.Close()
	executable, err := os.Executable()
	if err != nil {
		return err
	}
	if err := copyUpdateHelper(locations, executable); err != nil {
		return err
	}
	ready, readyName, err := createUpdateReadyEvent(sid)
	if err != nil {
		return err
	}
	defer syscall.CloseHandle(ready)
	command := exec.Command(locations.Helper, "--apply-update")
	command.Dir = locations.Directory
	command.Env = append(nodeEnvironment(os.Environ()), "WEBSHADE_UPDATE_PARENT_PID="+strconv.Itoa(os.Getpid()), updateReadyEnvironment+"="+readyName)
	command.SysProcAttr = &syscall.SysProcAttr{
		HideWindow: true, CreationFlags: createNoWindow, NoInheritHandles: true,
	}
	// The helper must outlive this process but must not inherit its app marker
	// or the locked descriptor/installer handles. It validates everything again.
	if err := command.Start(); err != nil {
		return errors.New("de updatehulp kon niet worden geopend; je kunt Webshade Mail opnieuw starten en de update opnieuw proberen")
	}
	// Stay alive until the helper has opened and authenticated this process.
	// Starting a process does not mean its application code has run yet.
	if err := waitForUpdateReady(ready, command.Process, time.Now().Add(updateHandoffTimeout)); err != nil {
		stopUnconfirmedUpdateHelper(command)
		return err
	}
	_ = command.Process.Release()
	return nil
}

func waitForOldLauncher(locations updateLocations, sid string, deadline time.Time) error {
	ready, err := openUpdateReadyEvent(os.Getenv(updateReadyEnvironment), sid)
	if err != nil {
		return err
	}
	defer syscall.CloseHandle(ready)
	pid, err := strconv.ParseUint(os.Getenv("WEBSHADE_UPDATE_PARENT_PID"), 10, 32)
	if err != nil || pid == 0 || int(pid) == os.Getpid() {
		return errors.New("start bijwerken vanuit de app; er is geen geldige updateoverdracht")
	}
	handle, err := syscall.OpenProcess(synchronize|0x1000 /* PROCESS_QUERY_LIMITED_INFORMATION */, false, uint32(pid))
	if err != nil {
		return fmt.Errorf("de vorige app is niet beschikbaar voor de updateoverdracht; open de app en probeer opnieuw (Windows-code %d)", windowsCode(err))
	}
	defer syscall.CloseHandle(handle)
	status, err := syscall.WaitForSingleObject(handle, 0)
	if err != nil || status != syscall.WAIT_TIMEOUT {
		return errors.New("de vorige app is al afgesloten vóór de updatebevestiging; open de app en probeer opnieuw")
	}
	buffer := make([]uint16, 32768)
	length := uint32(len(buffer))
	ok, _, queryErr := queryFullProcessImageNameW.Call(uintptr(handle), 0,
		uintptr(unsafe.Pointer(&buffer[0])), uintptr(unsafe.Pointer(&length)))
	if ok == 0 {
		return fmt.Errorf("de herkomst van de updateoverdracht kon niet worden gecontroleerd (Windows-code %d)", windowsCode(queryErr))
	}
	if !sameFilePath(syscall.UTF16ToString(buffer[:length]), locations.InstalledApp) {
		return errors.New("de updateoverdracht komt niet van de geïnstalleerde Webshade Mail-app")
	}
	remaining := time.Until(deadline)
	if remaining <= 0 {
		return errors.New("de vorige app is nog niet afgesloten; sluit haar af en probeer de update opnieuw")
	}
	if err := signalUpdateReady(ready); err != nil {
		return err
	}
	status, err = syscall.WaitForSingleObject(handle, uint32(remaining.Milliseconds()))
	if err != nil || status != syscall.WAIT_OBJECT_0 {
		return errors.New("de vorige app is nog niet afgesloten; sluit haar af en probeer de update opnieuw")
	}
	return nil
}

func waitForAppIdle(name string, deadline time.Time) error {
	for time.Now().Before(deadline) {
		status, err := checkRunning(name)
		if err != nil || status == checkFailed {
			return errors.New("de controle op een geopend mailprogramma is mislukt")
		}
		if status == checkIdle {
			return nil
		}
		time.Sleep(200 * time.Millisecond)
	}
	return errors.New("Webshade Mail of een andere installatie is nog actief; sluit die af en probeer de update opnieuw")
}

func startInstalledApplication(locations updateLocations, expectedVersion string) error {
	version, err := installedVersion(locations)
	if err != nil || version != expectedVersion {
		return errors.New("de verwachte programmaversie is niet volledig aanwezig; voer het installatiebestand opnieuw uit")
	}
	_, runtime, entry, err := applicationPaths(locations.InstalledApp)
	if err != nil {
		return err
	}
	for _, path := range []string{locations.InstalledApp, runtime, entry} {
		file, err := openLockedRegular(path)
		if err != nil {
			return errors.New("een benodigd programmaonderdeel ontbreekt; voer het installatiebestand opnieuw uit")
		}
		file.Close()
	}
	command := exec.Command(locations.InstalledApp)
	command.Dir = locations.InstallRoot
	command.Env = nodeEnvironment(os.Environ())
	command.SysProcAttr = &syscall.SysProcAttr{HideWindow: true, CreationFlags: createNoWindow, NoInheritHandles: true}
	if err := command.Start(); err != nil {
		return errors.New("de update is afgerond, maar de app kon niet worden geopend; open Webshade Mail via het startmenu")
	}
	_ = command.Process.Release()
	return nil
}

func reopenUnchangedInstallation(locations updateLocations, appMarker, before string) bool {
	if before == "" {
		return false
	}
	if status, err := checkRunning(appMarker); err != nil || status != checkIdle {
		return false
	}
	version, err := installedVersion(locations)
	if err != nil || version != buildVersion {
		return false
	}
	after, err := installationFingerprint(locations.InstallRoot)
	if err != nil || after != before {
		return false
	}
	return startInstalledApplication(locations, buildVersion) == nil
}

func applyUpdate(sid string) (resultErr error) {
	locations, err := locationsForUpdate(os.Getenv("LOCALAPPDATA"), buildVersion)
	if err != nil {
		return err
	}
	executable, err := os.Executable()
	if err != nil || !sameFilePath(executable, locations.Helper) {
		return errors.New("start bijwerken vanuit Webshade Mail; de updatehulp staat niet op de verwachte plaats")
	}
	updaterMarker, duplicate, err := acquireMarker(updaterMarkerName(sid))
	if err != nil {
		return err
	}
	releaseUpdaterMarker := func() {
		if updaterMarker != 0 {
			_ = syscall.CloseHandle(updaterMarker)
			updaterMarker = 0
		}
	}
	defer releaseUpdaterMarker()
	if duplicate {
		return errors.New("een eerdere update wordt nog uitgevoerd; wacht tot die klaar is")
	}
	logFile, logPath, err := openLog(os.Getenv("LOCALAPPDATA"), false)
	if err != nil {
		return err
	}
	defer logFile.Close()
	defer func() {
		if resultErr != nil {
			fmt.Fprintf(logFile, "[%s] Bijwerken niet afgerond: %v\n", time.Now().Format(time.RFC3339), resultErr)
		}
	}()
	deadline := time.Now().Add(45 * time.Second)
	if err := waitForOldLauncher(locations, sid, deadline); err != nil {
		return err
	}
	appMarker := mutexName(sid)
	if err := waitForAppIdle(appMarker, deadline); err != nil {
		return err
	}
	update, err := verifyPendingUpdate(locations, buildVersion, time.Now())
	if err != nil {
		return err
	}
	defer update.Close()
	if err := verifyHelperCopy(locations, executable); err != nil {
		return err
	}
	before, err := installationFingerprint(locations.InstallRoot)
	if err != nil {
		return errors.New("het bestaande programma kan niet volledig worden gecontroleerd; voer de update handmatig uit")
	}
	fmt.Fprintf(logFile, "[%s] Gecontroleerde update van %s naar %s wordt geïnstalleerd.\n", time.Now().Format(time.RFC3339), buildVersion, update.Descriptor.Version)
	command := exec.Command(update.InstallerPath, "/S")
	command.Dir = locations.Directory
	command.Env = nodeEnvironment(os.Environ())
	command.SysProcAttr = &syscall.SysProcAttr{HideWindow: true, CreationFlags: createNoWindow, NoInheritHandles: true}
	// NSIS acquires the app marker atomically itself. If another app instance
	// wins that race, silent installation fails closed. Never kill that app or
	// terminate an installer that may be in the middle of replacing files.
	if err := command.Run(); err != nil {
		var exitError *exec.ExitError
		code := -1
		if errors.As(err, &exitError) {
			code = exitError.ExitCode()
		}
		// A normal launcher refuses to touch bundled Node while this marker is
		// active. Release it exactly once before reopening a verified old app.
		releaseUpdaterMarker()
		reopened := reopenUnchangedInstallation(locations, appMarker, before)
		if code == checkActive {
			return errors.New("Webshade Mail of een andere installatie is intussen geopend; sluit die af en probeer de update opnieuw")
		}
		if reopened {
			return fmt.Errorf("de installer is niet afgerond (code %d); je ongewijzigde app is opnieuw geopend\n\nOpstartmeldingen: %s", code, logPath)
		}
		return fmt.Errorf("de installer is niet afgerond (code %d); je mailprofiel is niet verwijderd. Voer het gedownloade installatiebestand opnieuw uit\n\n%s", code, update.InstallerPath)
	}
	version, err := installedVersion(locations)
	if err != nil || version != update.Descriptor.Version {
		return errors.New("de installer is gestopt, maar de nieuwe versie kon niet worden bevestigd; voer het gedownloade installatiebestand opnieuw uit")
	}
	archiveErr := archiveAppliedUpdate(update)
	fmt.Fprintf(logFile, "[%s] Versie %s is geïnstalleerd.\n", time.Now().Format(time.RFC3339), version)
	releaseUpdaterMarker()
	if err := startInstalledApplication(locations, version); err != nil {
		return err
	}
	if archiveErr != nil {
		return archiveErr
	}
	return nil
}
