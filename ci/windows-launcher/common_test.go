package main

import (
	"os"
	"path/filepath"
	"reflect"
	"strings"
	"testing"
)

func TestNodeEnvironmentDoesNotUseInheritedDevelopmentFlags(t *testing.T) {
	env := []string{"LOCALAPPDATA=C:\\Users\\Rémon\\AppData\\Local", "NODE_OPTIONS=--require=unwanted.js", "node_path=unwanted", "PATH=unchanged", "=C:=C:\\Users\\Rémon"}
	want := []string{env[0], env[3], env[4], "WEBSHADE_NATIVE_LAUNCHER=1"}
	if got := nodeEnvironment(env); !reflect.DeepEqual(got, want) {
		t.Fatalf("got %#v, want %#v", got, want)
	}
	if len(env) != 5 {
		t.Fatal("original environment was modified")
	}
}

func TestProgramPathsRemainLiteralForSpacesAndUnicode(t *testing.T) {
	base := filepath.Join(t.TempDir(), "Rémon & vrienden", "Webshade Mail")
	root, node, entry, err := applicationPaths(filepath.Join(base, "Webshade-Mail.exe"))
	if err != nil {
		t.Fatal(err)
	}
	if root != base || node != filepath.Join(base, "runtime", "node.exe") || entry != filepath.Join(base, "app", "scripts", "windows-start.mjs") {
		t.Fatalf("unexpected paths: %q, %q, %q", root, node, entry)
	}
	if _, _, _, err := applicationPaths("Webshade-Mail.exe"); err == nil {
		t.Fatal("relative install location accepted")
	}
}

func TestMarkerIsStableAndDistinctForWindowsUsers(t *testing.T) {
	name := mutexName("S-1-5-21-1-2-3-1000")
	if name != mutexName("S-1-5-21-1-2-3-1000") || name == mutexName("S-1-5-21-1-2-3-1001") {
		t.Fatal("incorrect user-specific marker")
	}
	if !strings.HasPrefix(name, `Global\WebshadeMail.Desktop.`) || len(name) >= 260 {
		t.Fatalf("invalid Windows object name %q", name)
	}
}

func TestLogRotationRetainsPreviousStartupAndDoesNotTouchProfile(t *testing.T) {
	root := t.TempDir()
	profile := filepath.Join(root, "Webshade Mail", "profile")
	if err := os.MkdirAll(profile, 0700); err != nil {
		t.Fatal(err)
	}
	keyFile := filepath.Join(profile, "profile-settings.json")
	if err := os.WriteFile(keyFile, []byte("profile-key-unchanged"), 0600); err != nil {
		t.Fatal(err)
	}
	previousLog, logPath, err := openLog(root, true)
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(func() { _ = previousLog.Close() })
	// The production log is append-only. Windows does not permit Truncate on
	// that handle, so reach the rotation threshold through ordinary writes.
	if written, err := previousLog.WriteString(strings.Repeat("x", logLimit)); err != nil || written != logLimit {
		t.Fatalf("could not fill startup log: wrote %d bytes: %v", written, err)
	}
	if err := previousLog.Close(); err != nil {
		t.Fatal(err)
	}
	newLog, _, err := openLog(root, true)
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(func() { _ = newLog.Close() })
	if err := newLog.Close(); err != nil {
		t.Fatal(err)
	}
	info, err := os.Stat(logPath + ".1")
	if err != nil || info.Size() != logLimit {
		t.Fatal("previous startup log not retained")
	}
	data, err := os.ReadFile(keyFile)
	if err != nil || string(data) != "profile-key-unchanged" {
		t.Fatal("profile changed during log rotation")
	}
}

func TestLauncherOnlyAcceptsDocumentedModes(t *testing.T) {
	for _, args := range [][]string{{}, {"--check-running"}, {"--mutex-name"}, {"--apply-update"}} {
		if _, err := requestedMode(args); err != nil {
			t.Fatal(err)
		}
	}
	for _, args := range [][]string{{"--profile", "anything"}, {"--check-running", "extra"}, {"--open-existing"}} {
		if _, err := requestedMode(args); err == nil {
			t.Fatalf("unexpected options accepted: %#v", args)
		}
	}
}
