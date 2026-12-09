package main

import (
	"errors"
	"os"
	"path/filepath"
)

type checkedFile struct {
	*os.File
	release func()
}

func (file *checkedFile) Close() error {
	err := file.File.Close()
	if file.release != nil {
		file.release()
		file.release = nil
	}
	return err
}

func directoryChain(path string) ([]string, error) {
	if !filepath.IsAbs(path) {
		return nil, errors.New("een controlepad is niet absoluut")
	}
	var result []string
	for current := filepath.Clean(path); ; current = filepath.Dir(current) {
		result = append(result, current)
		if filepath.Dir(current) == current {
			break
		}
	}
	for i, j := 0, len(result)-1; i < j; i, j = i+1, j-1 {
		result[i], result[j] = result[j], result[i]
	}
	return result, nil
}
