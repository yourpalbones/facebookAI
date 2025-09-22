# GitHub Setup Guide

## Step 1: Create a GitHub Account (if you don't have one)
1. Go to [github.com](https://github.com)
2. Click "Sign up" and create your account
3. Verify your email address

## Step 2: Create a New Repository
1. Click the "+" icon in the top right corner
2. Select "New repository"
3. Repository name: `social-media-content-manager` (or whatever you prefer)
4. Description: "AI-powered social media content creation tool with trending topics, ChatGPT integration, and direct posting to Facebook/Twitter"
5. Make it **Public** (so you can access it from anywhere)
6. **DO NOT** check "Add a README file" (we already have one)
7. Click "Create repository"

## Step 3: Upload Your Code to GitHub

### Option A: Using GitHub Desktop (Easiest)
1. Download GitHub Desktop from [desktop.github.com](https://desktop.github.com)
2. Install and sign in with your GitHub account
3. Click "Clone a repository from the Internet"
4. Enter your repository URL: `https://github.com/YOUR_USERNAME/social-media-content-manager`
5. Choose a local folder to clone to
6. Copy all your project files into the cloned folder
7. In GitHub Desktop, you'll see all your files listed
8. Add a commit message: "Initial commit - Social Media Content Manager"
9. Click "Commit to main"
10. Click "Push origin" to upload to GitHub

### Option B: Using Git Command Line
1. Open Command Prompt or PowerShell in your project folder
2. Run these commands:

```bash
# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit - Social Media Content Manager"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR_USERNAME/social-media-content-manager.git

# Push to GitHub
git push -u origin main
```

### Option C: Using GitHub Web Interface (Manual Upload)
1. Go to your repository on GitHub
2. Click "uploading an existing file"
3. Drag and drop all your project files
4. Add commit message: "Initial commit - Social Media Content Manager"
5. Click "Commit changes"

## Step 4: Download at Home
1. Go to your repository on GitHub
2. Click the green "Code" button
3. Click "Download ZIP"
4. Extract the ZIP file on your home computer
5. Follow the setup instructions in README.md

## Step 5: Keep Your Code Updated
When you make changes:
1. Save your files
2. In GitHub Desktop: Commit and Push
3. Or using command line: `git add .`, `git commit -m "Your changes"`, `git push`

## Files to Include in Repository
Make sure these files are uploaded:
- `main.py`
- `requirements.txt`
- `README.md`
- `run_enhanced.bat`
- `install.bat`
- `src/` folder (all Python files)
- All `.md` files (documentation)
- All test files

## Security Note
- Your repository is public, so don't include any personal API keys or passwords
- The application uses your existing ChatGPT login, so no sensitive data is stored

## Quick Start at Home
1. Download the ZIP from GitHub
2. Extract to a folder
3. Run `install.bat` to install dependencies
4. Run `run_enhanced.bat` to start the application
5. Start creating amazing social media content!
