#!/usr/bin/env bash
set -euo pipefail
export JAVA_HOME="$JAVA_HOME_17_X64"
export PATH="$JAVA_HOME/bin:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$PATH"
image='system-images;android-34;google_apis;x86_64'
tools="$ANDROID_HOME/build-tools/36.0.0"
lib="$ANDROID_HOME/platforms/android-36/android.jar"
src=webshade-mail/packaging/android/app/src/main/java/nl/webshade/mail/NativeFonts.java
out=$(mktemp -d)
sdkmanager "platform-tools" "emulator" "platforms;android-36" "build-tools;36.0.0" "$image" >"$out/sdkmanager.log" || { tail -c 1024 "$out/sdkmanager.log"; exit 1; }
export ANDROID_USER_HOME="$HOME/.android"
export ANDROID_AVD_HOME="$ANDROID_USER_HOME/avd"
mkdir -p "$ANDROID_AVD_HOME"
avdmanager create avd --name fontcheck --package "$image" --device pixel_4 --force --path "$ANDROID_AVD_HOME/fontcheck.avd" <<<no
avdmanager list avd
test -s "$ANDROID_AVD_HOME/fontcheck.avd/config.ini"
if [[ ! -s "$ANDROID_AVD_HOME/fontcheck.ini" ]]; then
    printf 'avd.ini.encoding=UTF-8\npath=%s/fontcheck.avd\ntarget=android-34\n' "$ANDROID_AVD_HOME" >"$ANDROID_AVD_HOME/fontcheck.ini"
fi
"$ANDROID_HOME/emulator/emulator" -list-avds | grep -Fx fontcheck
accel=off
if [[ -c /dev/kvm ]]; then
    sudo chgrp "$(id -gn)" /dev/kvm
    sudo chmod g+rw /dev/kvm
    accel=on
fi
export ANDROID_SERIAL=emulator-5554
adb start-server
"$ANDROID_HOME/emulator/emulator" -accel-check || true
"$ANDROID_HOME/emulator/emulator" -avd fontcheck -port 5554 -accel "$accel" -no-window -no-audio -no-snapshot -no-boot-anim -gpu swiftshader -cores 2 -memory 2048 >"$out/emulator.log" 2>&1 &
emu=$!
trap 'kill "$emu" 2>/dev/null || true' EXIT

mkdir "$out/classes"
javac -encoding UTF-8 --release 8 -classpath "$lib" -d "$out/classes" "$src" device-test/FontProbe.java
jar cf "$out/classes.jar" -C "$out/classes" .
"$tools/d8" --lib "$lib" --min-api 26 --output "$out" "$out/classes.jar"
"$tools/aapt2" link -I "$lib" --manifest device-test/AndroidManifest.xml -o "$out/check.apk"
(cd "$out" && zip -q check.apk classes.dex)
"$tools/zipalign" -f 4 "$out/check.apk" "$out/aligned.apk"
keytool -genkeypair -keystore "$out/test.jks" -storepass android -keypass android -alias test -keyalg RSA -validity 2 -dname CN=FontProbe
"$tools/apksigner" sign --ks "$out/test.jks" --ks-pass pass:android --out "$out/test.apk" "$out/aligned.apk"

booted=0
for attempt in {1..75}; do
    if ! kill -0 "$emu" 2>/dev/null; then break; fi
    if [[ $(timeout 4 adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r' || true) == 1 ]]; then booted=1; break; fi
    sleep 3
done
if [[ $booted != 1 ]]; then
    tail -n 60 "$out/emulator.log"
    adb devices
    exit 1
fi
adb shell input keyevent 82
adb install "$out/test.apk"
adb logcat -c
adb shell am start -W -n nl.webshade.fontcheck/nl.webshade.mail.FontProbe
for attempt in {1..60}; do
    result=$(adb logcat -d -s WebshadeFontTest:I AndroidRuntime:E)
    if [[ "$result" == *"PASS families="* ]]; then echo "$result"; exit 0; fi
    if [[ "$result" == *"FAIL "* || "$result" == *"FATAL EXCEPTION"* ]]; then break; fi
    sleep 1
done
echo "$result"
exit 1
