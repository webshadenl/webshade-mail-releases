package main

import (
	"crypto/rand"
	"encoding/hex"
	"errors"
	"strings"
)

const updateReadyEnvironment = "WEBSHADE_UPDATE_READY_EVENT"

func updateReadyPrefix(sid string) string {
	return strings.Replace(mutexName(sid), `Global\WebshadeMail.Desktop.`, `Local\WebshadeMail.UpdateReady.`, 1) + "."
}

func newUpdateReadyName(sid string) (string, error) {
	var nonce [16]byte
	if _, err := rand.Read(nonce[:]); err != nil {
		return "", errors.New("de updateoverdracht kon niet veilig worden voorbereid")
	}
	return updateReadyPrefix(sid) + hex.EncodeToString(nonce[:]), nil
}

func validateUpdateReadyName(name, sid string) error {
	prefix := updateReadyPrefix(sid)
	if !strings.HasPrefix(name, prefix) || len(name) != len(prefix)+32 {
		return errors.New("start bijwerken vanuit de app; de bevestiging van de updateoverdracht ontbreekt of is ongeldig")
	}
	for _, character := range name[len(prefix):] {
		if !strings.ContainsRune("0123456789abcdef", character) {
			return errors.New("start bijwerken vanuit de app; de bevestiging van de updateoverdracht is ongeldig")
		}
	}
	return nil
}
