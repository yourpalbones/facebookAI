@echo off
echo Starting Social Media Content Manager (Simple Mode)...
echo.

REM Try to find Python
set PYTHON_CMD=
where python >nul 2>&1
if not errorlevel 1 (
    set PYTHON_CMD=python
    goto :run_app
)

where py >nul 2>&1
if not errorlevel 1 (
    set PYTHON_CMD=py
    goto :run_app
)

REM Try common Python installation paths
if exist "C:\Python311\python.exe" (
    set PYTHON_CMD=C:\Python311\python.exe
    goto :run_app
)

if exist "C:\Python312\python.exe" (
    set PYTHON_CMD=C:\Python312\python.exe
    goto :run_app
)

if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe" (
    set PYTHON_CMD=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe
    goto :run_app
)

if exist "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python312\python.exe" (
    set PYTHON_CMD=C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python312\python.exe
    goto :run_app
)

echo ERROR: Python not found
echo.
echo Please install Python from https://python.org
echo Make sure to check "Add Python to PATH" during installation
echo.
pause
exit /b 1

:run_app
echo Found Python: %PYTHON_CMD%
echo Starting application...
echo.

%PYTHON_CMD% main.py

if errorlevel 1 (
    echo.
    echo Application exited with an error.
    echo Check the logs directory for more information.
    pause
)
