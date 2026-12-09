package main

import (
	"bytes"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"
)

var updateTestTime = time.Date(2026, 12, 8, 15, 0, 0, 0, time.UTC)

func testDescriptor() (pendingUpdate, []byte) {
	installer := append([]byte("MZ"), bytes.Repeat([]byte("verified-installer"), 128)...)
	digest := sha256.Sum256(installer)
	return pendingUpdate{
		Schema: 1, Version: "0.5.1", CurrentVersion: "0.5.0",
		Repository: updateRepository, FileName: "Webshade-Mail-Setup-0.5.1-x64.exe",
		SHA256: hex.EncodeToString(digest[:]), Size: int64(len(installer)),
		CreatedAt: updateTestTime.Format(time.RFC3339Nano),
	}, installer
}

func descriptorJSON(t *testing.T, descriptor pendingUpdate) []byte {
	t.Helper()
	data, err := json.Marshal(descriptor)
	if err != nil {
		t.Fatal(err)
	}
	return data
}

func writeUpdateFixture(t *testing.T) (updateLocations, pendingUpdate) {
	t.Helper()
	locations, err := locationsForUpdate(t.TempDir(), "0.5.0")
	if err != nil {
		t.Fatal(err)
	}
	for _, path := range []string{locations.Directory, filepath.Dir(locations.InstalledConfig), filepath.Join(locations.InstallRoot, "runtime"), filepath.Join(locations.InstallRoot, "app", "scripts")} {
		if err := os.MkdirAll(path, 0700); err != nil {
			t.Fatal(err)
		}
	}
	descriptor, installer := testDescriptor()
	files := map[string][]byte{
		locations.InstalledApp:    []byte("MZoriginal-launcher"),
		locations.InstalledConfig: []byte(`{"name":"webshade-mail","version":"0.5.0"}`),
		filepath.Join(locations.InstallRoot, "runtime", "node.exe"):                 []byte("MZbundled-runtime"),
		filepath.Join(locations.InstallRoot, "app", "scripts", "windows-start.mjs"): []byte("// bootstrap fixture\n"),
		locations.Pending: descriptorJSON(t, descriptor),
		filepath.Join(locations.Directory, descriptor.FileName): installer,
	}
	for path, data := range files {
		if err := os.WriteFile(path, data, 0600); err != nil {
			t.Fatal(err)
		}
	}
	return locations, descriptor
}

func TestPendingUpdateAcceptsOnlyMatchingNewStableRelease(t *testing.T) {
	descriptor, _ := testDescriptor()
	parsed, err := parsePendingUpdate(descriptorJSON(t, descriptor), "0.5.0", updateTestTime)
	if err != nil || parsed != descriptor {
		t.Fatalf("valid update rejected: %#v %v", parsed, err)
	}
	mutations := map[string]func(*pendingUpdate){
		"wrong schema":             func(d *pendingUpdate) { d.Schema = 2 },
		"foreign repository":       func(d *pendingUpdate) { d.Repository = "someone/other" },
		"wrong installed version":  func(d *pendingUpdate) { d.CurrentVersion = "0.4.0" },
		"same version":             func(d *pendingUpdate) { d.Version = "0.5.0" },
		"downgrade":                func(d *pendingUpdate) { d.Version = "0.4.9" },
		"prerelease":               func(d *pendingUpdate) { d.Version = "0.6.0-beta.1" },
		"prefixed version":         func(d *pendingUpdate) { d.Version = "v0.5.1" },
		"leading zero":             func(d *pendingUpdate) { d.Version = "0.05.1" },
		"path traversal":           func(d *pendingUpdate) { d.FileName = "../" + d.FileName },
		"windows alternate stream": func(d *pendingUpdate) { d.FileName += ":evil.exe" },
		"wrong architecture":       func(d *pendingUpdate) { d.FileName = "Webshade-Mail-Setup-0.5.1-arm64.exe" },
		"uppercase digest":         func(d *pendingUpdate) { d.SHA256 = strings.ToUpper(d.SHA256) },
		"truncated digest":         func(d *pendingUpdate) { d.SHA256 = d.SHA256[:60] },
		"oversized installer":      func(d *pendingUpdate) { d.Size = maxInstallerBytes + 1 },
		"empty installer":          func(d *pendingUpdate) { d.Size = 0 },
		"invalid creation time":    func(d *pendingUpdate) { d.CreatedAt = "yesterday" },
		"future creation time":     func(d *pendingUpdate) { d.CreatedAt = updateTestTime.Add(time.Hour).Format(time.RFC3339) },
	}
	for name, mutate := range mutations {
		t.Run(name, func(t *testing.T) {
			candidate := descriptor
			mutate(&candidate)
			if _, err := parsePendingUpdate(descriptorJSON(t, candidate), "0.5.0", updateTestTime); err == nil {
				t.Fatal("unsafe update accepted")
			}
		})
	}
}

func TestPendingJSONRejectsDuplicateUnknownAndTrailingFields(t *testing.T) {
	descriptor, _ := testDescriptor()
	good := string(descriptorJSON(t, descriptor))
	for _, data := range []string{
		good[:len(good)-1] + `,"version":"0.9.9"}`,
		good[:len(good)-1] + `,"installPath":"C:\\anything"}`,
		good + `{}`,
		`null`, `[]`, `{`, strings.Repeat(" ", maxDescriptorBytes+1),
	} {
		if _, err := parsePendingUpdate([]byte(data), "0.5.0", updateTestTime); err == nil {
			t.Fatalf("invalid JSON descriptor accepted: %.60q", data)
		}
	}
}

func TestVersionsAreComparedNumerically(t *testing.T) {
	for _, item := range []struct {
		a, b string
		want int
	}{{"0.10.0", "0.9.9", 1}, {"1.0.0", "0.99.99", 1}, {"1.2.3", "1.2.3", 0}, {"1.2.3", "1.2.4", -1}} {
		got, err := compareVersions(item.a, item.b)
		if err != nil || got != item.want {
			t.Fatalf("compare(%q,%q)=%d,%v", item.a, item.b, got, err)
		}
	}
	if _, err := compareVersions("9999999999.0.0", "1.0.0"); err == nil {
		t.Fatal("overflow-sized version accepted")
	}
}

func TestInstallerVerificationRejectsTamperSizeAndWrongFormat(t *testing.T) {
	descriptor, payload := testDescriptor()
	for _, test := range []struct {
		name       string
		content    []byte
		adjustHash bool
	}{
		{"valid", payload, false},
		{"truncated", payload[:len(payload)-1], false},
		{"tampered", append(append([]byte{}, payload[:len(payload)-1]...), '!'), false},
		{"not Windows", bytes.Repeat([]byte("<"), len(payload)), true},
	} {
		t.Run(test.name, func(t *testing.T) {
			path := filepath.Join(t.TempDir(), "update.exe")
			if err := os.WriteFile(path, test.content, 0600); err != nil {
				t.Fatal(err)
			}
			file, err := openLockedRegular(path)
			if err != nil {
				t.Fatal(err)
			}
			defer file.Close()
			candidate := descriptor
			if test.adjustHash {
				digest := sha256.Sum256(test.content)
				candidate.SHA256 = hex.EncodeToString(digest[:])
			}
			err = validateInstaller(file, candidate)
			if (test.name == "valid") != (err == nil) {
				t.Fatalf("unexpected result %v", err)
			}
		})
	}
}

func TestPendingVerificationAndCompletionDoNotChangeProfile(t *testing.T) {
	locations, descriptor := writeUpdateFixture(t)
	profile := filepath.Join(filepath.Dir(locations.Directory), "profile")
	if err := os.MkdirAll(profile, 0700); err != nil {
		t.Fatal(err)
	}
	mail := filepath.Join(profile, "mail-store.json")
	if err := os.WriteFile(mail, []byte("unchanged encrypted mailbox"), 0600); err != nil {
		t.Fatal(err)
	}
	update, err := verifyPendingUpdate(locations, "0.5.0", updateTestTime)
	if err != nil {
		t.Fatal(err)
	}
	defer update.Close()
	if update.InstallerPath != filepath.Join(locations.Directory, descriptor.FileName) {
		t.Fatal("unexpected installer path")
	}
	if err := archiveAppliedUpdate(update); err != nil {
		t.Fatal(err)
	}
	if _, err := os.Stat(locations.Pending); !os.IsNotExist(err) {
		t.Fatal("pending descriptor was not consumed")
	}
	receipts, _ := filepath.Glob(filepath.Join(locations.Directory, "applied-update-0.5.1-*.json"))
	if len(receipts) != 1 {
		t.Fatal("completion receipt missing")
	}
	data, err := os.ReadFile(mail)
	if err != nil || string(data) != "unchanged encrypted mailbox" {
		t.Fatal("profile changed")
	}
}

func TestOldHelperCannotReplayAgainstAnUpdatedInstallation(t *testing.T) {
	locations, _ := writeUpdateFixture(t)
	if err := os.WriteFile(locations.InstalledConfig, []byte(`{"name":"webshade-mail","version":"0.6.0"}`), 0600); err != nil {
		t.Fatal(err)
	}
	if update, err := verifyPendingUpdate(locations, "0.5.0", updateTestTime); err == nil {
		update.Close()
		t.Fatal("old helper was allowed to downgrade a newer installation")
	}
	if _, err := os.Stat(locations.Pending); err != nil {
		t.Fatal("rejected descriptor should remain recoverable")
	}
}

func TestHelperMustBeExactCopyAtTheFixedLocation(t *testing.T) {
	locations, _ := writeUpdateFixture(t)
	if err := copyUpdateHelper(locations, locations.InstalledApp); err != nil {
		t.Fatal(err)
	}
	if err := verifyHelperCopy(locations, locations.Helper); err != nil {
		t.Fatal(err)
	}
	if err := copyUpdateHelper(locations, filepath.Join(t.TempDir(), "other.exe")); err == nil {
		t.Fatal("foreign launcher source accepted")
	}
	if err := verifyHelperCopy(locations, locations.InstalledApp); err == nil {
		t.Fatal("installed executable accepted as apply-update helper")
	}
	if err := os.WriteFile(locations.Helper, []byte("MZchanged-helper"), 0600); err != nil {
		t.Fatal(err)
	}
	if err := verifyHelperCopy(locations, locations.Helper); err == nil {
		t.Fatal("tampered helper accepted")
	}
}

func TestUpdateFilesAndAncestorDirectoriesCannotBeSymlinks(t *testing.T) {
	locations, descriptor := writeUpdateFixture(t)
	installer := filepath.Join(locations.Directory, descriptor.FileName)
	actual := filepath.Join(t.TempDir(), "payload.exe")
	if err := os.Rename(installer, actual); err != nil {
		t.Fatal(err)
	}
	if err := os.Symlink(actual, installer); err != nil {
		t.Skipf("symlink creation unavailable: %v", err)
	}
	if update, err := verifyPendingUpdate(locations, "0.5.0", updateTestTime); err == nil {
		update.Close()
		t.Fatal("symlinked installer accepted")
	}
	link := filepath.Join(t.TempDir(), "updates-link")
	if err := os.Symlink(locations.Directory, link); err != nil {
		t.Fatal(err)
	}
	if release, err := lockDirectoryTree(link); err == nil {
		release()
		t.Fatal("symlinked ancestor accepted")
	}
}

func TestInstallationFingerprintDetectsPartialUpdate(t *testing.T) {
	locations, _ := writeUpdateFixture(t)
	before, err := installationFingerprint(locations.InstallRoot)
	if err != nil {
		t.Fatal(err)
	}
	profile := filepath.Join(filepath.Dir(locations.Directory), "profile")
	if err := os.MkdirAll(profile, 0700); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(filepath.Join(profile, "mail-store.json"), []byte("private mail"), 0600); err != nil {
		t.Fatal(err)
	}
	unchanged, err := installationFingerprint(locations.InstallRoot)
	if err != nil || before != unchanged {
		t.Fatal("profile outside program should not affect program fingerprint")
	}
	if err := os.WriteFile(filepath.Join(locations.InstallRoot, "app", "scripts", "windows-start.mjs"), []byte("partial new version"), 0600); err != nil {
		t.Fatal(err)
	}
	after, err := installationFingerprint(locations.InstallRoot)
	if err != nil || before == after {
		t.Fatal("partially modified program was not detected")
	}
}

func TestNativeFlagCannotBeDisabledByInheritedEnvironment(t *testing.T) {
	env := nodeEnvironment([]string{"WEBSHADE_NATIVE_LAUNCHER=0", "webshade_native_launcher=wrong", "WEBSHADE_UPDATE_PARENT_PID=123", "webshade_update_ready_event=stale", "WEBSHADE_UPDATE_READY_EVENT=stale-too", "KEEP=1"})
	if strings.Join(env, "|") != "KEEP=1|WEBSHADE_NATIVE_LAUNCHER=1" {
		t.Fatalf("unexpected environment: %#v", env)
	}
}
