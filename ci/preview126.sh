set -euo pipefail
export PATH="$ANDROID_HOME/build-tools/36.0.0:$PATH"
jar="$ANDROID_HOME/platforms/android-36/android.jar"
if [[ ! -f "$jar" ]] || ! command -v d8; then sdkmanager "platforms;android-36" "build-tools;36.0.0"; fi
mkdir -p probe/{classes,dex}
cp ci/{Preview126,MainActivity}.java probe/
cp webshade-mail/packaging/android/app/src/main/java/nl/webshade/mail/{NativeNotifications,Holiday}.java probe/
cd probe
cat > AndroidManifest.xml <<'XML'
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="nl.webshade.mail">
 <uses-sdk android:minSdkVersion="26" android:targetSdkVersion="35"/>
 <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>
 <application android:label="Webshade Preview Test"><activity android:name=".MainActivity" android:exported="false"/></application>
 <instrumentation android:name=".Preview126" android:targetPackage="nl.webshade.mail"/>
</manifest>
XML
echo 'package nl.webshade.mail; class R {static class drawable { static final int ic_webshade_notification=android.R.drawable.ic_dialog_email; }}' > R.java
javac -source 11 -target 11 -classpath "$jar" -d classes *.java
d8 --min-api 26 --lib "$jar" --output dex classes/nl/webshade/mail/*.class
aapt2 link -I "$jar" --manifest AndroidManifest.xml -o probe.apk
zip -j probe.apk dex/classes.dex
keytool -genkeypair -alias probe -keystore probe.jks -storepass changeit -keypass changeit -keyalg RSA -validity 2 -dname CN=Probe
apksigner sign --ks probe.jks --ks-pass pass:changeit probe.apk
adb install -g probe.apk
adb shell am instrument -w nl.webshade.mail/.Preview126 | tee result.txt
grep -F PREVIEW_TEST_PASSED result.txt

