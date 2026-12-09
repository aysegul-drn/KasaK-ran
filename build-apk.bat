@echo off
rem Kullanim: build-apk.bat 192.168.1.20   (emulator icin 10.0.2.2) - Android Studio + JDK17 + ANDROID_HOME gerekir
if "%1"=="" (echo LAN IP gerekli: build-apk.bat 192.168.1.20 & exit /b 1)
if "%ANDROID_HOME%"=="" if "%ANDROID_SDK_ROOT%"=="" (echo ANDROID_HOME tanimli degil & exit /b 1)
cd /d "%~dp0frontend"
call npm install --no-audit --no-fund
set VITE_API_URL=http://%1:8000
call npm run build
if not exist android call npx cap add android
call npx cap sync android
pushd android & call gradlew.bat assembleDebug & popd
echo APK: frontend\android\app\build\outputs\apk\debug\app-debug.apk
