# Detailed Setup Guide

This guide provides step-by-step instructions for setting up the Social Media Content Manager application.

## Prerequisites

### System Requirements
- **Operating System**: Windows 10 or Windows 11
- **Python**: Version 3.8 or higher
- **Memory**: At least 4GB RAM
- **Storage**: At least 1GB free space
- **Internet**: Stable internet connection

### Required Accounts
1. **ChatGPT Account**: Plus or Pro subscription recommended
2. **Facebook Developer Account**: Free account
3. **Facebook Page**: A Facebook page to post to

## Step-by-Step Installation

### Step 1: Install Python

1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, **check "Add Python to PATH"**
3. Verify installation by opening Command Prompt and typing:
   ```bash
   python --version
   ```

### Step 2: Download the Application

1. Download or clone the application files
2. Extract to a folder (e.g., `C:\Users\YourName\Desktop\facebookAI`)

### Step 3: Install Dependencies

1. Open Command Prompt as Administrator
2. Navigate to the application folder:
   ```bash
   cd C:\Users\YourName\Desktop\facebookAI
   ```
3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

### Step 4: Setup Facebook Developer Account

#### 4.1 Create Facebook App

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click "My Apps" → "Create App"
3. Choose "Consumer" as app type
4. Fill in app details:
   - **App Name**: "Social Media Content Manager"
   - **App Contact Email**: Your email
   - **App Purpose**: Select appropriate purpose
5. Click "Create App"

#### 4.2 Configure App Settings

1. In your app dashboard, go to "Settings" → "Basic"
2. Note down your **App ID** and **App Secret**
3. Add your domain to "App Domains" (use `localhost` for testing)

#### 4.3 Add Facebook Login Product

1. In your app dashboard, click "Add Product"
2. Find "Facebook Login" and click "Set Up"
3. Go to "Facebook Login" → "Settings"
4. Add Valid OAuth Redirect URIs:
   - `https://localhost:8080/callback`
   - `http://localhost:8080/callback`

#### 4.4 Get Page Access Token

1. Go to [Facebook Graph API Explorer](https://developers.facebook.com/tools/explorer/)
2. Select your app from the dropdown
3. Click "Generate Access Token"
4. Select these permissions:
   - `pages_manage_posts`
   - `pages_read_engagement`
   - `pages_show_list`
5. Click "Generate Access Token"
6. Copy the generated token
7. Go to the token details and click "Generate Page Access Token"
8. Select your page and copy the **Page Access Token**

#### 4.5 Get Page ID

1. Go to your Facebook page
2. Click "About" in the left sidebar
3. Scroll down to find "Page ID"
4. Copy the Page ID number

### Step 5: First Run and Configuration

#### 5.1 Launch the Application

1. Open Command Prompt
2. Navigate to the application folder
3. Run the application:
   ```bash
   python main.py
   ```

#### 5.2 Configure Settings

1. Click "Settings" button or go to File → Settings
2. **ChatGPT Tab**:
   - Enter your ChatGPT email
   - Enter your ChatGPT password
   - Check "Auto login on startup" if desired
   - Click "Test Connection"

3. **Facebook Tab**:
   - Enter your Facebook App ID
   - Enter your Facebook App Secret
   - Enter your Page Access Token
   - Enter your Page ID
   - Click "Test Connection"

4. **Scraping Tab**:
   - Set refresh interval (default: 30 minutes)
   - Set max topics (default: 10)
   - Select which sources to scrape

5. Click "Save" to save all settings

### Step 6: Test the Application

#### 6.1 Test Web Scraping

1. Click "Refresh Topics" button
2. Wait for topics to load
3. Verify that trending topics appear in the list

#### 6.2 Test ChatGPT Integration

1. Select a topic from the list
2. Click "Create Post"
3. Wait for ChatGPT to generate content
4. Verify that content appears in the preview area

#### 6.3 Test Facebook Posting

1. With a generated post in the preview
2. Click "Post to Facebook"
3. Confirm the posting dialog
4. Check your Facebook page for the new post

## Troubleshooting Common Issues

### Issue 1: Chrome Driver Problems

**Symptoms**: Application fails to start or ChatGPT automation doesn't work

**Solution**:
1. Ensure Chrome browser is installed and up to date
2. The application should automatically download ChromeDriver
3. If issues persist, manually download ChromeDriver from [chromedriver.chromium.org](https://chromedriver.chromium.org/)

### Issue 2: ChatGPT Login Fails

**Symptoms**: "ChatGPT connection failed" error

**Solutions**:
1. Verify your email and password are correct
2. Check if you have 2FA enabled (may need to disable temporarily)
3. Ensure you have an active ChatGPT subscription
4. Try logging into ChatGPT manually in a browser first

### Issue 3: Facebook API Errors

**Symptoms**: "Facebook connection failed" or posting errors

**Solutions**:
1. Verify all Facebook credentials are correct
2. Check that your Page Access Token hasn't expired
3. Ensure your Facebook app has the necessary permissions
4. Verify your Page ID is correct

### Issue 4: Web Scraping Issues

**Symptoms**: No topics appear or "Error refreshing topics"

**Solutions**:
1. Check your internet connection
2. Some websites may temporarily block requests
3. Try refreshing topics again after a few minutes
4. Check the error logs in the `logs/` directory

### Issue 5: Permission Errors

**Symptoms**: "Permission denied" or file access errors

**Solutions**:
1. Run Command Prompt as Administrator
2. Ensure the application folder has proper permissions
3. Check that antivirus software isn't blocking the application

## Security Best Practices

### Credential Security

1. **Never share your credentials** with anyone
2. **Use strong passwords** for all accounts
3. **Enable 2FA** on your ChatGPT and Facebook accounts
4. **Regularly rotate** your Facebook access tokens

### Application Security

1. **Keep the application updated** with the latest version
2. **Don't run the application** on shared or public computers
3. **Regularly check** the error logs for suspicious activity
4. **Backup your settings** using the export feature

## Advanced Configuration

### Custom Prompts

You can modify the ChatGPT prompts by editing the `get_default_prompt` method in `src/chatgpt_automation.py`.

### Additional Scraping Sources

To add new scraping sources, modify the `scrape_all_sources` method in `src/web_scraper.py`.

### UI Customization

The UI can be customized by modifying the styles and layouts in `src/ui_components.py`.

## Maintenance

### Regular Tasks

1. **Update Dependencies**: Run `pip install -r requirements.txt --upgrade` monthly
2. **Check Error Logs**: Review logs in the `logs/` directory weekly
3. **Backup Settings**: Export your settings regularly
4. **Update Facebook Tokens**: Refresh Page Access Tokens as needed

### Performance Optimization

1. **Close Unused Browser Tabs**: Keep Chrome browser clean
2. **Restart Application**: Restart the application if it becomes slow
3. **Clear Logs**: Clear old log files periodically
4. **Monitor Memory Usage**: Close the application if memory usage is high

## Getting Help

### Self-Help Resources

1. **Error Logs**: Check `logs/error_log.txt` for detailed error information
2. **Test Connections**: Use the test buttons in settings to diagnose issues
3. **Documentation**: Review the README.md file for additional information

### Common Error Messages

- **"ChromeDriver not found"**: Install or update Chrome browser
- **"Login failed"**: Check credentials and account status
- **"API error"**: Verify API credentials and permissions
- **"Network error"**: Check internet connection and firewall settings

---

**Note**: This setup guide assumes you have basic computer skills. If you encounter issues not covered here, please check the error logs and ensure all prerequisites are properly installed.
