@echo off
echo Starting Enhanced Social Media Content Manager...
echo.

REM Try to find Python
where python >nul 2>nul
if %errorlevel% equ 0 (
    echo Found Python, starting application...
    python main.py
    goto :end
)

REM Try py command
where py >nul 2>nul
if %errorlevel% equ 0 (
    echo Found py command, starting application...
    py main.py
    goto :end
)

REM Try python3
where python3 >nul 2>nul
if %errorlevel% equ 0 (
    echo Found python3, starting application...
    python3 main.py
    goto :end
)

echo.
echo Error: Python is not installed or not in PATH
echo.
echo Please install Python from https://python.org
echo Or run: python main.py
echo.
pause

:end
