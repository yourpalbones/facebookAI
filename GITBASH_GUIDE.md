# Git Bash Upload Guide

## Step 1: Create GitHub Repository
1. Go to [github.com](https://github.com) and sign in
2. Click the "+" icon → "New repository"
3. Repository name: `social-media-content-manager`
4. Description: "AI-powered social media content creation tool"
5. Make it **Public**
6. **DO NOT** check "Add a README file"
7. Click "Create repository"

## Step 2: Open Git Bash
1. Right-click in your project folder (`C:\Users\CCESC\Desktop\facebookAI`)
2. Select "Git Bash Here"
3. A black terminal window will open

## Step 3: Upload Your Code
Copy and paste these commands **one at a time** in Git Bash:

```bash
# Initialize git repository
git init
```

```bash
# Add all files
git add .
```

```bash
# Create first commit
git commit -m "Initial commit - Social Media Content Manager"
```

```bash
# Add your GitHub repository (replace YOUR_USERNAME with your actual GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/social-media-content-manager.git
```

```bash
# Push to GitHub
git push -u origin main
```

## Step 4: Enter Your GitHub Credentials
When prompted:
- **Username**: Your GitHub username
- **Password**: Your GitHub password (or Personal Access Token if you have 2FA enabled)

## Step 5: Verify Upload
1. Go to your repository on GitHub
2. You should see all your files listed
3. Your code is now on GitHub!

## Step 6: Download at Home
1. Go to your repository on GitHub
2. Click the green "Code" button
3. Click "Download ZIP"
4. Extract the ZIP file on your home computer
5. Run `install.bat` then `run_enhanced.bat`

## Making Updates Later
When you make changes to your code:

```bash
# Add changes
git add .

# Commit changes
git commit -m "Updated features"

# Push to GitHub
git push
```

## Troubleshooting

### If you get "remote origin already exists":
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/social-media-content-manager.git
```

### If you get authentication errors:
- Make sure you're using your GitHub username and password
- If you have 2FA enabled, use a Personal Access Token instead of password

### If you get "main branch" errors:
```bash
git branch -M main
git push -u origin main
```

## Quick Commands Summary
```bash
git init
git add .
git commit -m "Initial commit - Social Media Content Manager"
git remote add origin https://github.com/YOUR_USERNAME/social-media-content-manager.git
git push -u origin main
```

That's it! Your code will be on GitHub and you can access it from anywhere.
