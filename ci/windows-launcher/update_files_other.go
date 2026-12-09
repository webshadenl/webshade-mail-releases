//go:build !windows

package main

import (
	"errors"
	"os"
	"path/filepath"
)

// Portable validation supports unit tests. Windows builds use share-mode locks
// and reparse-point checks in update_files_windows.go instead.
func lockDirectoryTree(path string) (func(), error) {
	chain, err := directoryChain(path)
	if err != nil {
		return nil, err
	}
	for _, directory := range chain {
		info, err := os.Lstat(directory)
		if err != nil {
			return nil, err
		}
		if !info.IsDir() || info.Mode()&os.ModeSymlink != 0 {
			return nil, errors.New("het controlepad bevat een onveilige mapverwijzing")
		}
	}
	return func() {}, nil
}

func openLockedRegular(path string) (*checkedFile, error) {
	release, err := lockDirectoryTree(filepath.Dir(path))
	if err != nil {
		return nil, err
	}
	info, err := os.Lstat(path)
	if err != nil || !info.Mode().IsRegular() {
		release()
		return nil, errors.New("het controlebestand is geen regulier bestand zonder verwijzingen")
	}
	file, err := os.Open(path)
	if err != nil {
		release()
		return nil, err
	}
	opened, err := file.Stat()
	if err != nil || !os.SameFile(info, opened) {
		file.Close()
		release()
		return nil, errors.New("het controlebestand is tussentijds gewijzigd")
	}
	return &checkedFile{File: file, release: release}, nil
}
