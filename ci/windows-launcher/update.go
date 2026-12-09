package main

import (
	"bytes"
	"crypto/rand"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"regexp"
	"strconv"
	"strings"
	"time"
)

const (
	updateExitCode       = 76
	updateRepository     = "webshadenl/webshade-mail-releases"
	maxInstallerBytes    = 256 * 1024 * 1024
	maxDescriptorBytes   = 8192
	maxLauncherBytes     = 32 * 1024 * 1024
	maxInstallationBytes = 512 * 1024 * 1024
)

var stableVersion = regexp.MustCompile(`^(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})$`)
var digestPattern = regexp.MustCompile(`^[a-f0-9]{64}$`)

type pendingUpdate struct {
	Schema         int    `json:"schema"`
	Version        string `json:"version"`
	CurrentVersion string `json:"currentVersion"`
	Repository     string `json:"repository"`
	FileName       string `json:"fileName"`
	SHA256         string `json:"sha256"`
	Size           int64  `json:"size"`
	CreatedAt      string `json:"createdAt"`
}

type updateLocations struct {
	Directory       string
	Pending         string
	Helper          string
	InstallRoot     string
	InstalledApp    string
	InstalledConfig string
}

func locationsForUpdate(localAppData, version string) (updateLocations, error) {
	if !filepath.IsAbs(localAppData) || !stableVersion.MatchString(version) {
		return updateLocations{}, errors.New("de vaste update- of programmamap is ongeldig")
	}
	directory := filepath.Join(filepath.Clean(localAppData), "Webshade Mail", "updates")
	installation := filepath.Join(filepath.Clean(localAppData), "Programs", "Webshade Mail")
	return updateLocations{
		Directory: directory, Pending: filepath.Join(directory, "pending-update.json"),
		Helper:      filepath.Join(directory, "Webshade-Mail-Updater-"+version+".exe"),
		InstallRoot: installation, InstalledApp: filepath.Join(installation, "Webshade-Mail.exe"),
		InstalledConfig: filepath.Join(installation, "app", "package.json"),
	}, nil
}

func sameFilePath(a, b string) bool {
	// This package is built for Windows in production. Case-insensitive path
	// comparison also keeps portable tests representative of that filesystem.
	return strings.EqualFold(filepath.Clean(a), filepath.Clean(b))
}

func compareVersions(a, b string) (int, error) {
	if !stableVersion.MatchString(a) || !stableVersion.MatchString(b) {
		return 0, errors.New("de versienummers moeten de vorm 1.2.3 hebben")
	}
	aa, bb := strings.Split(a, "."), strings.Split(b, ".")
	for i := 0; i < 3; i++ {
		left, _ := strconv.ParseUint(aa[i], 10, 32)
		right, _ := strconv.ParseUint(bb[i], 10, 32)
		if left < right {
			return -1, nil
		}
		if left > right {
			return 1, nil
		}
	}
	return 0, nil
}

func parsePendingUpdate(data []byte, current string, now time.Time) (pendingUpdate, error) {
	var descriptor pendingUpdate
	if len(data) == 0 || len(data) > maxDescriptorBytes {
		return descriptor, errors.New("de updateopdracht ontbreekt of is te groot")
	}
	// Reject duplicate keys as well as unknown fields, so no two parsers can
	// disagree about the version, filename or digest being authorised.
	decoder := json.NewDecoder(bytes.NewReader(data))
	first, err := decoder.Token()
	if err != nil || first != json.Delim('{') {
		return descriptor, errors.New("de updateopdracht is geen geldig JSON-object")
	}
	seen := make(map[string]bool)
	for decoder.More() {
		key, err := decoder.Token()
		name, ok := key.(string)
		if err != nil || !ok || seen[name] {
			return descriptor, errors.New("de updateopdracht bevat dubbele of ongeldige velden")
		}
		seen[name] = true
		var value json.RawMessage
		if err := decoder.Decode(&value); err != nil {
			return descriptor, errors.New("de updateopdracht bevat ongeldige gegevens")
		}
	}
	if _, err := decoder.Token(); err != nil {
		return descriptor, errors.New("de updateopdracht is niet volledig")
	}
	var extra json.RawMessage
	if err := decoder.Decode(&extra); !errors.Is(err, io.EOF) {
		return descriptor, errors.New("de updateopdracht bevat onverwachte aanvullende gegevens")
	}
	decoder = json.NewDecoder(bytes.NewReader(data))
	decoder.DisallowUnknownFields()
	if err := decoder.Decode(&descriptor); err != nil {
		return descriptor, errors.New("de updateopdracht bevat onbekende of ongeldige velden")
	}
	if descriptor.Schema != 1 || descriptor.Repository != updateRepository || descriptor.CurrentVersion != current {
		return descriptor, errors.New("de updateopdracht hoort niet bij deze installatie")
	}
	comparison, err := compareVersions(descriptor.Version, current)
	if err != nil || comparison <= 0 {
		return descriptor, errors.New("de update is geen nieuwere, geldige versie")
	}
	if descriptor.FileName != "Webshade-Mail-Setup-"+descriptor.Version+"-x64.exe" {
		return descriptor, errors.New("de bestandsnaam van de update is ongeldig")
	}
	if !digestPattern.MatchString(descriptor.SHA256) || descriptor.Size < 2 || descriptor.Size > maxInstallerBytes {
		return descriptor, errors.New("de controlecode of grootte van de update is ongeldig")
	}
	created, err := time.Parse(time.RFC3339Nano, descriptor.CreatedAt)
	if err != nil || created.IsZero() || created.Before(time.Date(2000, 1, 1, 0, 0, 0, 0, time.UTC)) || created.After(now.Add(5*time.Minute)) {
		return descriptor, errors.New("de datum van de updateopdracht is ongeldig")
	}
	return descriptor, nil
}

func readLimitedFile(path string, maximum int64) ([]byte, error) {
	file, err := openLockedRegular(path)
	if err != nil {
		return nil, err
	}
	defer file.Close()
	info, err := file.Stat()
	if err != nil || info.Size() > maximum {
		return nil, errors.New("het controlebestand is niet leesbaar of is te groot")
	}
	data, err := io.ReadAll(io.LimitReader(file, maximum+1))
	if err != nil || int64(len(data)) > maximum {
		return nil, errors.New("het controlebestand kon niet volledig worden gelezen")
	}
	return data, nil
}

func installedVersion(locations updateLocations) (string, error) {
	data, err := readLimitedFile(locations.InstalledConfig, 128*1024)
	if err != nil {
		return "", errors.New("de geïnstalleerde versie kan niet veilig worden gecontroleerd")
	}
	var config struct {
		Name    string `json:"name"`
		Version string `json:"version"`
	}
	if json.Unmarshal(data, &config) != nil || config.Name != "webshade-mail" || !stableVersion.MatchString(config.Version) {
		return "", errors.New("de versiegegevens van het geïnstalleerde programma zijn ongeldig")
	}
	return config.Version, nil
}

type fileForVerification interface {
	io.Reader
	io.ReaderAt
	io.Seeker
	Stat() (os.FileInfo, error)
}

func hashOpenFile(file fileForVerification, maximum int64) (string, int64, error) {
	if _, err := file.Seek(0, io.SeekStart); err != nil {
		return "", 0, err
	}
	hash := sha256.New()
	size, err := io.Copy(hash, io.LimitReader(file, maximum+1))
	if err != nil || size > maximum {
		return "", size, errors.New("het bestand kan niet volledig of veilig worden gecontroleerd")
	}
	return hex.EncodeToString(hash.Sum(nil)), size, nil
}

func validateInstaller(file fileForVerification, descriptor pendingUpdate) error {
	info, err := file.Stat()
	if err != nil || info.Size() != descriptor.Size {
		return errors.New("de update heeft niet de verwachte bestandsgrootte; download hem opnieuw")
	}
	header := make([]byte, 2)
	if _, err := file.ReadAt(header, 0); err != nil || !bytes.Equal(header, []byte("MZ")) {
		return errors.New("de download is geen Windows-installatiebestand")
	}
	digest, size, err := hashOpenFile(file, maxInstallerBytes)
	if err != nil || size != descriptor.Size || digest != descriptor.SHA256 {
		return errors.New("de update komt niet overeen met de gecontroleerde download; download hem opnieuw")
	}
	return nil
}

type verifiedUpdate struct {
	Locations      updateLocations
	Descriptor     pendingUpdate
	DescriptorHash [32]byte
	InstallerPath  string
	installer      *checkedFile
	descriptorFile *checkedFile
	release        func()
}

func (update *verifiedUpdate) Close() {
	if update.installer != nil {
		_ = update.installer.Close()
		update.installer = nil
	}
	if update.descriptorFile != nil {
		_ = update.descriptorFile.Close()
		update.descriptorFile = nil
	}
	if update.release != nil {
		update.release()
		update.release = nil
	}
}

func verifyPendingUpdate(locations updateLocations, current string, now time.Time) (_ *verifiedUpdate, resultErr error) {
	release, err := lockDirectoryTree(locations.Directory)
	if err != nil {
		return nil, fmt.Errorf("de updatesmap kan niet veilig worden gebruikt: %w", err)
	}
	update := &verifiedUpdate{Locations: locations, release: release}
	defer func() {
		if resultErr != nil {
			update.Close()
		}
	}()
	update.descriptorFile, err = openLockedRegular(locations.Pending)
	if err != nil {
		return nil, errors.New("de updateopdracht ontbreekt; open Webshade Mail en kies de update opnieuw")
	}
	data, err := io.ReadAll(io.LimitReader(update.descriptorFile, maxDescriptorBytes+1))
	if err != nil {
		return nil, errors.New("de updateopdracht kon niet worden gelezen")
	}
	update.Descriptor, err = parsePendingUpdate(data, current, now)
	if err != nil {
		return nil, err
	}
	update.DescriptorHash = sha256.Sum256(data)
	version, err := installedVersion(locations)
	if err != nil || version != current {
		return nil, errors.New("het geïnstalleerde programma is inmiddels veranderd; open de app en controleer opnieuw op updates")
	}
	update.InstallerPath = filepath.Join(locations.Directory, update.Descriptor.FileName)
	update.installer, err = openLockedRegular(update.InstallerPath)
	if err != nil {
		return nil, errors.New("het gedownloade installatiebestand ontbreekt of is niet veilig te openen")
	}
	if err := validateInstaller(update.installer, update.Descriptor); err != nil {
		return nil, err
	}
	return update, nil
}

func verifyHelperCopy(locations updateLocations, executable string) error {
	if !sameFilePath(executable, locations.Helper) {
		return errors.New("start de update vanuit Webshade Mail; de updatehulp staat niet op de verwachte plaats")
	}
	current, err := openLockedRegular(locations.InstalledApp)
	if err != nil {
		return errors.New("de oorspronkelijke Webshade Mail-starttoepassing ontbreekt")
	}
	defer current.Close()
	helper, err := openLockedRegular(executable)
	if err != nil {
		return errors.New("de updatehulp kan niet veilig worden gecontroleerd")
	}
	defer helper.Close()
	currentHash, _, firstErr := hashOpenFile(current, maxLauncherBytes)
	helperHash, _, secondErr := hashOpenFile(helper, maxLauncherBytes)
	if firstErr != nil || secondErr != nil || currentHash != helperHash {
		return errors.New("de updatehulp komt niet overeen met het geïnstalleerde programma")
	}
	return nil
}

func copyUpdateHelper(locations updateLocations, executable string) error {
	if !sameFilePath(executable, locations.InstalledApp) {
		return errors.New("automatisch bijwerken werkt alleen vanuit de vaste Windows-installatie")
	}
	source, err := openLockedRegular(executable)
	if err != nil {
		return err
	}
	defer source.Close()
	info, err := source.Stat()
	if err != nil || info.Size() < 2 || info.Size() > maxLauncherBytes {
		return errors.New("de Windows-starttoepassing kan niet veilig worden gekopieerd")
	}
	if _, err := os.Lstat(locations.Helper); err == nil {
		existing, err := openLockedRegular(locations.Helper)
		if err != nil {
			return errors.New("de bestaande updatehulp is een onveilige verwijzing of is nog in gebruik")
		}
		existing.Close()
	} else if !os.IsNotExist(err) {
		return err
	}
	// Reusing an identical existing helper is safe and avoids replacing a
	// running executable. Any changed or redirected copy is rejected/replaced
	// only by the atomic rename below; no executable path from JSON is used.
	if verifyHelperCopy(locations, locations.Helper) == nil {
		return nil
	}
	temporary, err := os.CreateTemp(locations.Directory, ".updater-*.tmp")
	if err != nil {
		return errors.New("de tijdelijke updatehulp kan niet worden gemaakt")
	}
	temporaryPath := temporary.Name()
	defer os.Remove(temporaryPath)
	if err := temporary.Chmod(0600); err != nil {
		temporary.Close()
		return err
	}
	size, copyErr := io.Copy(temporary, io.LimitReader(source, maxLauncherBytes+1))
	syncErr := temporary.Sync()
	closeErr := temporary.Close()
	if copyErr != nil || syncErr != nil || closeErr != nil || size != info.Size() {
		return errors.New("de updatehulp kon niet volledig worden gekopieerd")
	}
	if err := os.Rename(temporaryPath, locations.Helper); err != nil {
		return errors.New("de updatehulp kon niet worden klaargezet; sluit een eerdere update en probeer opnieuw")
	}
	return verifyHelperCopy(locations, locations.Helper)
}

func archiveAppliedUpdate(update *verifiedUpdate) error {
	if update.descriptorFile != nil {
		_ = update.descriptorFile.Close()
		update.descriptorFile = nil
	}
	data, err := readLimitedFile(update.Locations.Pending, maxDescriptorBytes)
	if err != nil || sha256.Sum256(data) != update.DescriptorHash {
		return errors.New("de update is geïnstalleerd, maar de updateopdracht is tussentijds gewijzigd")
	}
	var unique [8]byte
	if _, err := rand.Read(unique[:]); err != nil {
		return err
	}
	archive := filepath.Join(update.Locations.Directory, "applied-update-"+update.Descriptor.Version+"-"+hex.EncodeToString(unique[:])+".json")
	if err := os.Rename(update.Locations.Pending, archive); err != nil {
		return errors.New("de update is geïnstalleerd, maar de afgeronde updateopdracht kon niet worden opgeborgen")
	}
	return nil
}

// Used only to decide whether it is safe to reopen the previous application
// after a failed installer. A partially replaced installation must not run.
func installationFingerprint(root string) (string, error) {
	release, err := lockDirectoryTree(root)
	if err != nil {
		return "", err
	}
	defer release()
	hash := sha256.New()
	var total int64
	count := 0
	err = filepath.WalkDir(root, func(path string, entry os.DirEntry, walkErr error) error {
		if walkErr != nil {
			return walkErr
		}
		if entry.Type()&os.ModeSymlink != 0 {
			return errors.New("de programmamap bevat een bestandsverwijzing")
		}
		if entry.IsDir() {
			unlock, err := lockDirectoryTree(path)
			if err != nil {
				return err
			}
			unlock()
			return nil
		}
		count++
		if count > 20000 {
			return errors.New("de programmamap bevat onverwacht veel bestanden")
		}
		file, err := openLockedRegular(path)
		if err != nil {
			return err
		}
		digest, size, err := hashOpenFile(file, maxInstallationBytes-total)
		file.Close()
		if err != nil {
			return err
		}
		total += size
		if total > maxInstallationBytes {
			return errors.New("de programmamap is onverwacht groot")
		}
		relative, _ := filepath.Rel(root, path)
		fmt.Fprintf(hash, "%s\x00%d\x00%s\n", filepath.ToSlash(relative), size, digest)
		return nil
	})
	if err != nil {
		return "", err
	}
	return hex.EncodeToString(hash.Sum(nil)), nil
}
