#!/usr/bin/env bash
# Kullanım: bash build-apk.sh <BILGISAYAR_LAN_IP>   (örn. 192.168.1.20; emülatör için 10.0.2.2)
# Önkoşul (bir kez): Android Studio (SDK) + JDK 17, ANDROID_HOME tanımlı.
set -e; cd "$(dirname "$0")/frontend"
IP=${1:?"LAN IP gerekli: bash build-apk.sh 192.168.1.20"}
[ -n "$ANDROID_HOME$ANDROID_SDK_ROOT" ] || { echo "ANDROID_HOME tanımlı değil (Android Studio kur)"; exit 1; }
npm install --no-audit --no-fund
VITE_API_URL="http://$IP:8000" npm run build
[ -d android ] || npx cap add android
npx cap sync android
(cd android && ./gradlew assembleDebug)
echo "APK: frontend/android/app/build/outputs/apk/debug/app-debug.apk"
