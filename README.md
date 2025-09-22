# Social Media Content Manager

A Windows desktop application for managing social media content creation and posting using **FREE methods only**. This application scrapes trending topics from free public sources with smart filtering, generates posts using ChatGPT's web interface, and provides manual Facebook posting workflow.

## Features

### Core Functionality
- **Smart Web Scraping**: Scrape 100 trending topics with time-based prioritization (last 4 hours → 12 hours → 24 hours → 48 hours)
- **Content Filtering**: Exclude low-quality content (power rankings, discussion threads, polls, etc.)
- **Quality Scoring**: Prioritize high-engagement content (500+ upvotes, 100+ comments, breaking news)
- **ChatGPT Integration**: Automate login with Gmail support to your existing ChatGPT account
- **Manual Facebook Posting**: Copy posts to clipboard and open Facebook for manual posting
- **Image Support**: Add images to posts before sharing
- **Search & Filter**: Real-time search and filtering of topics
- **Local Storage**: Secure encrypted storage of settings and credentials

### Smart Content Filtering
**EXCLUDES low-quality content:**
- Power rankings, weekly threads, administrative posts
- Discussion threads, game threads, daily/weekly recurring posts
- Polls, surveys, generic question posts
- Meta Reddit posts, moderator announcements
- Old news (over 24 hours unless still trending)

**PRIORITIZES high-quality content:**
- Breaking news and developing stories
- High engagement posts (500+ upvotes, 100+ comments)
- Player trades, signings, injuries, sports drama
- Celebrity news, scandals, controversies
- Game launches, movie releases, major updates
- Emotional hooks (big wins, upsets, comebacks)

### Free Data Sources
- **Reddit**: r/sports, r/nfl, r/nba, r/movies, r/gaming, r/entertainment (sorted by Hot, Rising, New)
- **ESPN**: Recent sports headlines (last 24 hours)
- **IMDB**: Trending movies (current day)
- **Gaming News**: IGN RSS feeds (recent posts only)
- **Entertainment**: Entertainment Weekly RSS feeds (recent posts only)
- **Google Trends**: Trending searches (filtered by last 4-24 hours)

### ChatGPT Integration (NO API COSTS)
- Uses Selenium WebDriver to automate ChatGPT web interface
- **Gmail Login Support**: Automatically detects and uses Gmail authentication
- Login using your existing ChatGPT credentials
- Sends trending topic + "Create engaging social media post about this"
- Extracts generated post from ChatGPT response
- Uses your existing ChatGPT subscription (Plus/Pro) instead of API charges

## Installation

### Prerequisites
- Windows 10/11
- Python 3.8 or higher
- Chrome browser (for Selenium automation)
- ChatGPT account (Plus/Pro recommended for better performance)
- Facebook Developer account (for Graph API access)

### Step 1: Clone or Download
```bash
git clone <repository-url>
cd facebookAI
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Setup Facebook Developer Account
1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create a new app
3. Add "Facebook Login" product
4. Get your App ID and App Secret
5. Generate a Page Access Token for your Facebook page

**Note**: The application now uses manual Facebook posting workflow. You can skip this step if you prefer manual posting.

### Step 4: Run the Application
```bash
# Run the enhanced version
run_enhanced.bat

# Or manually run
python main.py
```

## GitHub Setup

### Upload to GitHub
1. Create a new repository on [GitHub](https://github.com)
2. Follow the detailed guide in `GITHUB_SETUP.md`
3. Upload all project files to your repository

### Download at Home
1. Go to your GitHub repository
2. Click "Code" → "Download ZIP"
3. Extract and run `install.bat` then `run_enhanced.bat`

### Keep Updated
- Make changes locally
- Commit and push to GitHub
- Download updated version at home

## Configuration

### First Time Setup

1. **Launch the application**
2. **Go to Settings** (File → Settings or click Settings button)
3. **Configure ChatGPT**:
   - Enter your ChatGPT email and password
   - Enable "Auto login on startup" if desired
   - Test the connection

4. **Configure Facebook**:
   - Enter your Facebook App ID and App Secret
   - Enter your Page Access Token
   - Enter your Facebook Page ID
   - Test the connection

5. **Configure Scraping**:
   - Set refresh interval (default: 30 minutes)
   - Set maximum topics to display (default: 10)
   - Select which sources to scrape from

## Usage

### Basic Workflow

1. **Refresh Topics**: Click "Refresh Topics" to scrape the latest 50 trending topics with time-based filtering
2. **Search/Filter**: Use the search box to filter topics by title, source, or category
3. **Select Topic**: Click on a topic from the list (shows timestamp, engagement score, and source)
4. **Create Post**: Click "Create Post" to generate content using ChatGPT
5. **Review Post**: Check the generated post in the preview area
6. **Add Image** (optional): Click "Select Image" to add an image
7. **Copy & Post**: 
   - Click "Copy Post" to copy to clipboard
   - Click "Copy & Open Facebook" to copy and open Facebook in browser
   - Manually paste and post to your Facebook page

### Advanced Features

- **Save Drafts**: Save posts for later editing
- **Find Alternatives**: Get alternative topic suggestions
- **Test Connections**: Verify ChatGPT and Facebook connections
- **Export/Import Settings**: Backup and restore your configuration

## File Structure

```
facebookAI/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── src/
│   ├── __init__.py
│   ├── web_scraper.py     # Web scraping functionality
│   ├── chatgpt_automation.py  # ChatGPT automation
│   ├── facebook_api.py    # Facebook Graph API integration
│   ├── settings_manager.py    # Settings and credentials management
│   ├── ui_components.py   # User interface components
│   └── error_handler.py   # Error handling and logging
├── logs/                  # Log files (created automatically)
├── settings.json          # Application settings (created automatically)
├── credentials.enc        # Encrypted credentials (created automatically)
└── key.key               # Encryption key (created automatically)
```

## Security Features

- **Encrypted Credentials**: All sensitive data is encrypted using Fernet encryption
- **Local Storage**: All data is stored locally on your machine
- **No Cloud Storage**: No data is sent to external servers (except for the intended services)
- **Secure Logging**: Error logs are stored locally with sensitive data filtered out

## Troubleshooting

### Common Issues

1. **Chrome Driver Issues**:
   - Ensure Chrome browser is installed and up to date
   - The application will automatically download the correct ChromeDriver

2. **ChatGPT Login Issues**:
   - Verify your credentials are correct
   - Check if you have 2FA enabled (may require additional setup)
   - Ensure you have an active ChatGPT subscription

3. **Facebook API Issues**:
   - Verify your App ID, App Secret, and Page Access Token
   - Ensure your Facebook app has the necessary permissions
   - Check that your Page Access Token hasn't expired

4. **Web Scraping Issues**:
   - Some websites may block automated requests
   - The application includes rate limiting to avoid being blocked
   - If a source fails, others will continue to work

### Error Logs

- Check the `logs/` directory for detailed error information
- Error logs are automatically created and rotated
- Use the "Test Connection" buttons in settings to diagnose issues

## Legal and Ethical Considerations

### Important Notes

- **Respect Website Terms**: This application scrapes public data from various websites. Ensure you comply with their terms of service.
- **Rate Limiting**: The application includes built-in rate limiting to avoid overwhelming servers.
- **Content Responsibility**: You are responsible for all content posted to your social media accounts.
- **ChatGPT Usage**: This application uses your existing ChatGPT subscription. Ensure you comply with OpenAI's terms of service.

### Recommended Practices

- Review all generated content before posting
- Don't post copyrighted material without permission
- Respect intellectual property rights
- Use appropriate hashtags and avoid spam
- Follow Facebook's community guidelines

## Contributing

This is a standalone application, but if you want to contribute:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is provided as-is for educational and personal use. Please ensure you comply with all applicable terms of service for the services you're using.

## Support

For issues and questions:

1. Check the troubleshooting section above
2. Review the error logs in the `logs/` directory
3. Ensure all dependencies are properly installed
4. Verify your credentials and API access

## Version History

- **v1.0**: Initial release with core functionality
  - Web scraping from multiple free sources
  - ChatGPT web interface automation
  - Facebook Graph API integration
  - Secure credential storage
  - Comprehensive error handling

---

**Disclaimer**: This application is for educational and personal use only. Users are responsible for complying with all applicable terms of service and legal requirements. The developers are not responsible for any misuse of this application.
