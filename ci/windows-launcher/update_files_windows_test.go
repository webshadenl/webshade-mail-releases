//go:build windows

package main

import (
	"os"
	"path/filepath"
	"testing"
)

func TestWindowsVerifiedInstallerCannotBeChangedWhileLocked(t *testing.T) {
	path := filepath.Join(t.TempDir(), "installer.exe")
	if err := os.WriteFile(path, []byte("MZverified"), 0600); err != nil {
		t.Fatal(err)
	}
	file, err := openLockedRegular(path)
	if err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(path, []byte("MZchanged"), 0600); err == nil {
		file.Close()
		t.Fatal("an installer could be modified while verification lock was held")
	}
	if err := os.Rename(path, path+".renamed"); err == nil {
		file.Close()
		t.Fatal("an installer could be swapped while verification lock was held")
	}
	file.Close()
	if err := os.WriteFile(path, []byte("MZchanged"), 0600); err != nil {
		t.Fatal("write lock was not released:", err)
	}
	if err := os.Rename(path, path+".renamed"); err != nil {
		t.Fatal("rename lock was not released:", err)
	}
}

func TestWindowsVerifiedDirectoryCannotBeReplacedWhileLocked(t *testing.T) {
	path := filepath.Join(t.TempDir(), "updates")
	if err := os.Mkdir(path, 0700); err != nil {
		t.Fatal(err)
	}
	release, err := lockDirectoryTree(path)
	if err != nil {
		t.Fatal(err)
	}
	if err := os.Rename(path, path+".changed"); err == nil {
		release()
		t.Fatal("directory could be replaced during update verification")
	}
	release()
	if err := os.Rename(path, path+".changed"); err != nil {
		t.Fatal("directory lock was not released:", err)
	}
}
