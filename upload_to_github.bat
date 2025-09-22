@echo off
echo GitHub Upload Helper
echo ====================
echo.

echo This script will help you prepare your files for GitHub upload.
echo.

echo Step 1: Create a GitHub repository
echo - Go to https://github.com
echo - Click "New repository"
echo - Name it: social-media-content-manager
echo - Make it Public
echo - Don't add README (we have one)
echo.

echo Step 2: Choose your upload method
echo.
echo Option A: GitHub Desktop (Easiest)
echo - Download from https://desktop.github.com
echo - Clone your repository
echo - Copy files to cloned folder
echo - Commit and push
echo.

echo Option B: Command Line
echo - Open Command Prompt in this folder
echo - Run: git init
echo - Run: git add .
echo - Run: git commit -m "Initial commit"
echo - Run: git remote add origin YOUR_REPO_URL
echo - Run: git push -u origin main
echo.

echo Option C: Manual Upload
echo - Go to your repository on GitHub
echo - Click "uploading an existing file"
echo - Drag and drop all files
echo - Commit changes
echo.

echo Files to upload:
echo - main.py
echo - requirements.txt
echo - README.md
echo - run_enhanced.bat
echo - install.bat
echo - src/ folder (all Python files)
echo - All .md files
echo - .gitignore
echo.

echo Press any key to open the detailed guide...
pause >nul

echo Opening detailed guide...
start GITHUB_SETUP.md

echo.
echo Good luck with your upload!
pause
