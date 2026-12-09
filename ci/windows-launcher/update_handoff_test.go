package main

import (
	"strings"
	"testing"
)

func TestUpdateReadyEventIsBoundToUserAndAttempt(t *testing.T) {
	sid := "S-1-5-21-1-2-3-1000"
	first, err := newUpdateReadyName(sid)
	if err != nil {
		t.Fatal(err)
	}
	second, err := newUpdateReadyName(sid)
	if err != nil || first == second {
		t.Fatal("update attempts did not get independent names")
	}
	if err := validateUpdateReadyName(first, sid); err != nil {
		t.Fatal(err)
	}
	for _, value := range []string{"", first[:len(first)-1], first + "0", first + "\x00", strings.Replace(first, "Local\\", "Global\\", 1), first[:len(first)-1] + "G"} {
		if validateUpdateReadyName(value, sid) == nil {
			t.Fatalf("invalid event name accepted: %q", value)
		}
	}
	if validateUpdateReadyName(first, "S-1-5-21-1-2-3-1001") == nil {
		t.Fatal("another user's event accepted")
	}
}
