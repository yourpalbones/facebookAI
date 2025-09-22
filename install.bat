@echo off
echo Social Media Content Manager - Installation Script
echo ================================================
echo.

REM Check if Python is installed
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8 or higher:
    echo 1. Go to https://python.org/downloads/
    echo 2. Download and install Python
    echo 3. Make sure to check "Add Python to PATH" during installation
    echo 4. Restart this script after installation
    echo.
    pause
    exit /b 1
)

echo Python found:
python --version

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo Installing required packages...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

REM Create necessary directories
echo.
echo Creating directories...
if not exist "logs" mkdir logs

REM Check Chrome installation
echo.
echo Checking Chrome browser...
reg query "HKEY_CURRENT_USER\Software\Google\Chrome\BLBeacon" >nul 2>&1
if errorlevel 1 (
    reg query "HKEY_LOCAL_MACHINE\SOFTWARE\Google\Chrome\BLBeacon" >nul 2>&1
    if errorlevel 1 (
        echo WARNING: Chrome browser not found
        echo Please install Google Chrome for ChatGPT automation to work
        echo Download from: https://www.google.com/chrome/
    ) else (
        echo Chrome browser found
    )
) else (
    echo Chrome browser found
)

REM Test ChromeDriver installation
echo.
echo Testing ChromeDriver installation...
python -c "from webdriver_manager.chrome import ChromeDriverManager; print('ChromeDriver test:', ChromeDriverManager().install())" 2>nul
if errorlevel 1 (
    echo WARNING: ChromeDriver installation may have issues
    echo If you encounter ChromeDriver errors, run: install_chromedriver.bat
) else (
    echo ChromeDriver installation test passed
)

echo.
echo ================================================
echo Installation completed successfully!
echo.
echo Next steps:
echo 1. Run 'run.bat' to start the application
echo 2. Configure your ChatGPT and Facebook credentials in Settings
echo 3. Read SETUP_GUIDE.md for detailed configuration instructions
echo.
echo Press any key to exit...
pause >nul
