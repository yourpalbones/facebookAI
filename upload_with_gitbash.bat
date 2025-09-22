@echo off
echo Git Bash Upload Helper
echo ======================
echo.

echo This will help you upload your project to GitHub using Git Bash.
echo.

echo Step 1: Create a GitHub repository first
echo - Go to https://github.com
echo - Click "New repository"
echo - Name: social-media-content-manager
echo - Make it Public
echo - Don't add README
echo.

echo Step 2: Get your repository URL
echo - After creating the repository, copy the URL
echo - It looks like: https://github.com/YOUR_USERNAME/social-media-content-manager.git
echo.

echo Step 3: Open Git Bash
echo - Right-click in this folder
echo - Select "Git Bash Here"
echo - Copy and paste these commands one by one:
echo.

echo Commands to run in Git Bash:
echo ============================
echo git init
echo git add .
echo git commit -m "Initial commit - Social Media Content Manager"
echo git remote add origin YOUR_REPOSITORY_URL_HERE
echo git push -u origin main
echo.

echo Step 4: Enter your GitHub username and password when prompted
echo.

echo Press any key to open the detailed guide...
pause >nul

echo Opening detailed Git Bash guide...
start GITBASH_GUIDE.md

echo.
echo Ready to upload? Right-click in this folder and select "Git Bash Here"!
pause
