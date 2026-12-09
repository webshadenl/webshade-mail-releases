//go:build windows

package main

import (
	"errors"
	"os"
	"path/filepath"
	"syscall"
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
	t.Cleanup(func() { _ = file.Close() })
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
	parent := filepath.Join(t.TempDir(), "parent")
	path := filepath.Join(parent, "updates")
	if err := os.MkdirAll(path, 0700); err != nil {
		t.Fatal(err)
	}
	release, err := lockDirectoryTree(path)
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(release)
	for _, directory := range []string{path, parent} {
		if err := os.Rename(directory, directory+".changed"); err == nil {
			t.Fatalf("checked directory could be replaced during update verification: %s", directory)
		}
	}
	if err := os.Remove(path); err == nil {
		t.Fatal("checked directory could be deleted during update verification")
	}
	// Holding the namespace stable must still allow the updater to create and
	// rename its own child files. It does not lock unrelated directory contents.
	child := filepath.Join(path, "helper-copy.tmp")
	if err := os.WriteFile(child, []byte("MZcopy"), 0600); err != nil {
		t.Fatal("directory lock prevented creating a child file:", err)
	}
	if err := os.Rename(child, child+".ready"); err != nil {
		t.Fatal("directory lock prevented renaming a child file:", err)
	}
	if err := os.Remove(child + ".ready"); err != nil {
		t.Fatal("directory lock prevented removing a child file:", err)
	}
	release()
	if err := os.Rename(path, path+".changed"); err != nil {
		t.Fatal("directory lock was not released:", err)
	}
	if err := os.Rename(parent, parent+".changed"); err != nil {
		t.Fatal("ancestor directory lock was not released:", err)
	}
	if err := os.Remove(filepath.Join(parent+".changed", "updates.changed")); err != nil {
		t.Fatal("directory deletion lock was not released:", err)
	}
}

func TestWindowsDirectoryLockRejectsExistingDeleteAccessAndReleasesAncestors(t *testing.T) {
	parent := filepath.Join(t.TempDir(), "parent")
	path := filepath.Join(parent, "updates")
	if err := os.MkdirAll(path, 0700); err != nil {
		t.Fatal(err)
	}
	encoded, err := syscall.UTF16PtrFromString(path)
	if err != nil {
		t.Fatal(err)
	}
	handle, err := syscall.CreateFile(encoded, 0x00010000, /* DELETE */
		syscall.FILE_SHARE_READ|syscall.FILE_SHARE_WRITE|syscall.FILE_SHARE_DELETE,
		nil, syscall.OPEN_EXISTING,
		syscall.FILE_FLAG_BACKUP_SEMANTICS|syscall.FILE_FLAG_OPEN_REPARSE_POINT, 0)
	if err != nil {
		t.Fatal(err)
	}
	closeDeleteHandle := func() {
		if handle != syscall.InvalidHandle {
			_ = syscall.CloseHandle(handle)
			handle = syscall.InvalidHandle
		}
	}
	t.Cleanup(closeDeleteHandle)
	release, err := lockDirectoryTree(path)
	if err == nil {
		release()
		t.Fatal("directory was accepted while an existing handle could rename it")
	}
	if !errors.Is(err, syscall.Errno(32)) { // ERROR_SHARING_VIOLATION
		t.Fatalf("expected a sharing conflict with existing delete access, got %v", err)
	}
	closeDeleteHandle()
	// Acquisition opened every ancestor before failing on the leaf. None of
	// those earlier handles may survive the failure or pin the parent directory.
	if err := os.Rename(parent, parent+".changed"); err != nil {
		t.Fatal("failed directory-lock acquisition leaked an ancestor handle:", err)
	}
}
