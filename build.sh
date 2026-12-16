#!/usr/bin/env bash
set -euo pipefail
if [[ -n "${1:-}" ]]; then INPUT_APK="$(realpath "$1")"; else INPUT_APK=""; fi
if [[ -n "${APKTOOL_JAR:-}" ]]; then APKTOOL_JAR="$(realpath "$APKTOOL_JAR")"; fi
cd "$(dirname "$0")/.."
mkdir -p .work dist
APK_URL='https://github.com/brunodev85/winlator/releases/download/v11.3.0/Winlator_11.3.apk'
APK_SHA='5593adf02d807874fed7a734bdc90b9bbbdd85aae1f4403c38369f17799630dc'
JAR_URL='https://github.com/iBotPeaches/Apktool/releases/download/v2.12.1/apktool_2.12.1.jar'
if [[ -n "$INPUT_APK" ]]; then cp "$INPUT_APK" .work/base.apk; else curl --fail --location --retry 3 "$APK_URL" -o .work/base.apk; fi
printf '%s  %s\n' "$APK_SHA" .work/base.apk | sha256sum --check
if [[ -n "${APKTOOL_JAR:-}" ]]; then cp "$APKTOOL_JAR" .work/apktool.jar; else curl --fail --location --retry 3 "$JAR_URL" -o .work/apktool.jar; fi
SDK="${ANDROID_SDK_ROOT:-${ANDROID_HOME:-}}"
BT="${BUILD_TOOLS_DIR:-$SDK/build-tools/35.0.0}"
[[ -x "$BT/apksigner" && -x "$BT/zipalign" ]] || { echo 'Android SDK build-tools 35.0.0 missing'; exit 1; }
java -jar .work/apktool.jar d -f -s .work/base.apk -o .work/decoded
python3 tools/brand.py .work/decoded branding/logo.png
mkdir -p .work/decoded/lib/arm64-v8a
cp native/libboraemu.so .work/decoded/lib/arm64-v8a/
java -jar .work/apktool.jar b .work/decoded -o .work/unsigned.apk
# 16 KiB alignment of uncompressed native libs, where applicable.
"$BT/zipalign" -P 16 -f 4 .work/unsigned.apk .work/aligned.apk
# Local test signing key; keep it for updates. Never publish a private release key.
if [[ ! -f .work/local-test.jks ]]; then
  keytool -genkeypair -keystore .work/local-test.jks -storepass android -keypass android -alias bora-test -keyalg RSA -keysize 2048 -validity 3650 -dname 'CN=Bora Games Local Test'
fi
OUT=dist/GTA6Mobile_FanLauncher_ARM64.apk
"$BT/apksigner" sign --ks .work/local-test.jks --ks-pass pass:android --key-pass pass:android --out "$OUT" .work/aligned.apk
"$BT/apksigner" verify --verbose "$OUT"
"$BT/zipalign" -c -P 16 4 "$OUT"
python3 tools/check_payload.py .work/base.apk "$OUT" native/libboraemu.so dist/payload-report.json
sha256sum "$OUT" > dist/SHA256SUMS.txt
cp README.md dist/README.md
printf '\nBUILD COMPLETE: %s\n' "$OUT"
