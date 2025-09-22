@echo off
echo ChromeDriver Installation Script
echo ================================
echo.

REM Check if Chrome is installed
echo Checking Chrome installation...
reg query "HKEY_CURRENT_USER\Software\Google\Chrome\BLBeacon" >nul 2>&1
if errorlevel 1 (
    reg query "HKEY_LOCAL_MACHINE\SOFTWARE\Google\Chrome\BLBeacon" >nul 2>&1
    if errorlevel 1 (
        echo ERROR: Chrome browser not found
        echo Please install Google Chrome first from: https://www.google.com/chrome/
        pause
        exit /b 1
    )
)

echo Chrome browser found.

REM Get Chrome version
echo Getting Chrome version...
for /f "tokens=2 delims= " %%i in ('reg query "HKEY_CURRENT_USER\Software\Google\Chrome\BLBeacon" /v version 2^>nul') do set CHROME_VERSION=%%i
if "%CHROME_VERSION%"=="" (
    for /f "tokens=2 delims= " %%i in ('reg query "HKEY_LOCAL_MACHINE\SOFTWARE\Google\Chrome\BLBeacon" /v version 2^>nul') do set CHROME_VERSION=%%i
)

if "%CHROME_VERSION%"=="" (
    echo WARNING: Could not determine Chrome version
    set CHROME_VERSION=latest
) else (
    echo Chrome version: %CHROME_VERSION%
)

REM Create chromedriver directory
if not exist "chromedriver" mkdir chromedriver

REM Download ChromeDriver
echo.
echo Downloading ChromeDriver...
echo This may take a few minutes...

REM Try to download the latest ChromeDriver
powershell -Command "& {[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $url = 'https://chromedriver.storage.googleapis.com/LATEST_RELEASE'; $version = Invoke-RestMethod -Uri $url; $downloadUrl = 'https://chromedriver.storage.googleapis.com/' + $version + '/chromedriver_win32.zip'; $output = 'chromedriver.zip'; Write-Host 'Downloading ChromeDriver version:' $version; Invoke-WebRequest -Uri $downloadUrl -OutFile $output}"

if errorlevel 1 (
    echo ERROR: Failed to download ChromeDriver
    echo Please download manually from: https://chromedriver.chromium.org/
    pause
    exit /b 1
)

REM Extract ChromeDriver
echo Extracting ChromeDriver...
powershell -Command "Expand-Archive -Path 'chromedriver.zip' -DestinationPath 'chromedriver' -Force"

if errorlevel 1 (
    echo ERROR: Failed to extract ChromeDriver
    pause
    exit /b 1
)

REM Clean up
del chromedriver.zip

REM Verify installation
if exist "chromedriver\chromedriver.exe" (
    echo.
    echo SUCCESS: ChromeDriver installed successfully!
    echo Location: %CD%\chromedriver\chromedriver.exe
    echo.
    echo You can now run the application.
) else (
    echo ERROR: ChromeDriver installation failed
    echo Please download manually from: https://chromedriver.chromium.org/
)

echo.
pause
