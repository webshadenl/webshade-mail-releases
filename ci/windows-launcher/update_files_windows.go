//go:build windows

package main

import (
	"errors"
	"os"
	"path/filepath"
	"syscall"
)

// Directory handles request FILE_LIST_DIRECTORY and exclude FILE_SHARE_DELETE.
// An attributes-only handle does not participate in Windows sharing checks and
// therefore cannot prevent its directory from being renamed. Together with
// OPEN_REPARSE_POINT, these handles keep the checked path stable until release.
func lockDirectoryTree(path string) (func(), error) {
	chain, err := directoryChain(path)
	if err != nil {
		return nil, err
	}
	var handles []syscall.Handle
	release := func() {
		for i := len(handles) - 1; i >= 0; i-- {
			_ = syscall.CloseHandle(handles[i])
		}
		handles = nil
	}
	for _, directory := range chain {
		encoded, err := syscall.UTF16PtrFromString(directory)
		if err != nil {
			release()
			return nil, err
		}
		handle, err := syscall.CreateFile(encoded, 0x81, /* FILE_LIST_DIRECTORY | FILE_READ_ATTRIBUTES */
			syscall.FILE_SHARE_READ|syscall.FILE_SHARE_WRITE, nil, syscall.OPEN_EXISTING,
			syscall.FILE_FLAG_BACKUP_SEMANTICS|syscall.FILE_FLAG_OPEN_REPARSE_POINT, 0)
		if err != nil {
			release()
			return nil, err
		}
		handles = append(handles, handle)
		var info syscall.ByHandleFileInformation
		if err := syscall.GetFileInformationByHandle(handle, &info); err != nil ||
			info.FileAttributes&syscall.FILE_ATTRIBUTE_REPARSE_POINT != 0 ||
			info.FileAttributes&syscall.FILE_ATTRIBUTE_DIRECTORY == 0 {
			release()
			return nil, errors.New("het controlepad bevat een onveilige mapverwijzing")
		}
	}
	return release, nil
}

func openLockedRegular(path string) (*checkedFile, error) {
	release, err := lockDirectoryTree(filepath.Dir(path))
	if err != nil {
		return nil, err
	}
	encoded, err := syscall.UTF16PtrFromString(path)
	if err != nil {
		release()
		return nil, err
	}
	handle, err := syscall.CreateFile(encoded, syscall.GENERIC_READ,
		syscall.FILE_SHARE_READ, nil, syscall.OPEN_EXISTING,
		syscall.FILE_FLAG_OPEN_REPARSE_POINT, 0)
	if err != nil {
		release()
		return nil, err
	}
	var info syscall.ByHandleFileInformation
	if err := syscall.GetFileInformationByHandle(handle, &info); err != nil ||
		info.FileAttributes&(syscall.FILE_ATTRIBUTE_REPARSE_POINT|syscall.FILE_ATTRIBUTE_DIRECTORY) != 0 ||
		info.NumberOfLinks != 1 {
		syscall.CloseHandle(handle)
		release()
		return nil, errors.New("het controlebestand is geen regulier bestand zonder verwijzingen")
	}
	return &checkedFile{File: os.NewFile(uintptr(handle), path), release: release}, nil
}
