package main

import (
	"crypto/sha256"
	"encoding/hex"
	"errors"
	"fmt"
	"os"
	"path/filepath"
	"strings"
)

const (
	checkIdle   = 0
	checkActive = 10
	checkFailed = 20
	logLimit    = 2 * 1024 * 1024
)

var buildVersion = "0.5.2"

func requestedMode(args []string) (string, error) {
	if len(args) == 0 {
		return "start", nil
	}
	if len(args) == 1 && args[0] == "--check-running" {
		return "check", nil
	}
	if len(args) == 1 && args[0] == "--mutex-name" {
		return "mutex-name", nil
	}
	if len(args) == 1 && args[0] == "--apply-update" {
		return "apply-update", nil
	}
	return "", errors.New("deze startoptie wordt niet ondersteund; open Webshade Mail via de snelkoppeling")
}

// The SID makes the lock independent of the installation path and distinct for
// different Windows users, including across login sessions. Its hash keeps
// the kernel object name short; Global mutexes do not require elevation.
func mutexName(sid string) string {
	digest := sha256.Sum256([]byte(sid))
	return `Global\WebshadeMail.Desktop.` + hex.EncodeToString(digest[:16])
}

func applicationPaths(executable string) (root, runtime, entry string, err error) {
	if !filepath.IsAbs(executable) {
		return "", "", "", errors.New("de programmamap kan niet worden bepaald")
	}
	root = filepath.Dir(filepath.Clean(executable))
	runtime = filepath.Join(root, "runtime", "node.exe")
	entry = filepath.Join(root, "app", "scripts", "windows-start.mjs")
	return root, runtime, entry, nil
}

// Use the bundled runtime without inherited machine-global Node development
// flags. Arguments are passed through os/exec, never through cmd.exe or a shell.
func nodeEnvironment(env []string) []string {
	result := make([]string, 0, len(env))
	for _, value := range env {
		key, _, _ := strings.Cut(value, "=")
		if strings.EqualFold(key, "NODE_OPTIONS") || strings.EqualFold(key, "NODE_PATH") || strings.EqualFold(key, "WEBSHADE_NATIVE_LAUNCHER") || strings.EqualFold(key, "WEBSHADE_UPDATE_PARENT_PID") || strings.EqualFold(key, updateReadyEnvironment) {
			continue
		}
		result = append(result, value)
	}
	return append(result, "WEBSHADE_NATIVE_LAUNCHER=1")
}

func openLog(localAppData string, rotate bool) (*os.File, string, error) {
	if !filepath.IsAbs(localAppData) {
		return nil, "", errors.New("Windows heeft geen geldige lokale gebruikersmap opgegeven")
	}
	directory := filepath.Join(localAppData, "Webshade Mail", "logs")
	if err := os.MkdirAll(directory, 0700); err != nil {
		return nil, "", fmt.Errorf("de map voor opstartmeldingen kan niet worden gemaakt: %w", err)
	}
	path := filepath.Join(directory, "startup.log")
	if rotate {
		if info, err := os.Stat(path); err == nil && info.Size() >= logLimit {
			// Log rotation must not prevent a working app from starting. Windows
			// can refuse a rename while another process still has a handle open.
			_ = os.Remove(path + ".1")
			_ = os.Rename(path, path+".1")
		}
	}
	file, err := os.OpenFile(path, os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0600)
	if err != nil {
		return nil, path, fmt.Errorf("het bestand met opstartmeldingen kan niet worden geopend: %w", err)
	}
	return file, path, nil
}
