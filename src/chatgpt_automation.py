"""
ChatGPT Web Interface Automation using Selenium
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import logging
import os
from typing import Optional

class ChatGPTAutomation:
    def __init__(self):
        self.driver = None
        self.logger = logging.getLogger(__name__)
        self.is_logged_in = False
        
    def setup_driver(self):
        """Setup Chrome WebDriver with appropriate options"""
        try:
            chrome_options = Options()
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # Allow popups for OAuth flows
            chrome_options.add_argument("--disable-popup-blocking")
            chrome_options.add_argument("--disable-extensions")
            
            # Keep browser open for debugging
            # chrome_options.add_argument("--headless")
            
            # Try multiple methods to get ChromeDriver
            service = None
            try:
                # Method 1: Use webdriver-manager
                self.logger.info("Attempting to install ChromeDriver via webdriver-manager...")
                service = Service(ChromeDriverManager().install())
            except Exception as e1:
                self.logger.warning(f"webdriver-manager failed: {e1}")
                try:
                    # Method 2: Try to find ChromeDriver in PATH
                    self.logger.info("Attempting to use ChromeDriver from PATH...")
                    service = Service()  # No path specified, uses PATH
                except Exception as e2:
                    self.logger.warning(f"PATH ChromeDriver failed: {e2}")
                    try:
                        # Method 3: Try common installation paths
                        self.logger.info("Attempting to find ChromeDriver in common paths...")
                        common_paths = [
                            "chromedriver.exe",
                            "./chromedriver.exe",
                            "C:/chromedriver/chromedriver.exe",
                            "C:/Program Files/chromedriver/chromedriver.exe"
                        ]
                        
                        for path in common_paths:
                            if os.path.exists(path):
                                self.logger.info(f"Found ChromeDriver at: {path}")
                                service = Service(path)
                                break
                                
                        if not service:
                            raise Exception("ChromeDriver not found in any common paths")
                            
                    except Exception as e3:
                        self.logger.error(f"All ChromeDriver methods failed: {e3}")
                        raise Exception(f"Could not setup ChromeDriver. Please install ChromeDriver manually. Error: {e3}")
            
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            # Set window size for better popup handling
            self.driver.set_window_size(1200, 800)
            
            self.logger.info("Chrome WebDriver setup successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Error setting up WebDriver: {e}")
            return False
            
    def login(self, email: str, password: str) -> bool:
        """Login to ChatGPT web interface with Gmail support"""
        try:
            if not self.driver:
                if not self.setup_driver():
                    return False
                    
            self.logger.info("Navigating to ChatGPT login page")
            self.driver.get("https://chat.openai.com/auth/login")
            
            # Wait for page to load
            time.sleep(3)
            
            # Click login button
            login_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Log in')]"))
            )
            login_button.click()
            
            # Wait for email input
            email_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            email_input.clear()
            email_input.send_keys(email)
            
            # Click continue
            continue_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            continue_button.click()
            
            # Wait a moment for the page to process
            time.sleep(2)
            
            # Check if Gmail login is available (multiple possible selectors)
            gmail_selectors = [
                "//button[contains(text(), 'Continue with Google')]",
                "//button[contains(text(), 'Gmail')]",
                "//button[contains(@class, 'google')]",
                "//div[contains(text(), 'Continue with Google')]",
                "//a[contains(text(), 'Continue with Google')]"
            ]
            
            gmail_button = None
            for selector in gmail_selectors:
                try:
                    gmail_button = WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    break
                except TimeoutException:
                    continue
                    
            if gmail_button:
                self.logger.info("Gmail login detected, using Gmail authentication")
                gmail_button.click()
                
                # Handle Gmail login flow
                return self.handle_gmail_login(email, password)
            else:
                # Regular email/password login
                self.logger.info("Using regular email/password login")
                return self.handle_regular_login(password)
                
        except TimeoutException:
            self.logger.error("Login timeout - please check credentials")
            return False
        except Exception as e:
            self.logger.error(f"Error during login: {e}")
            return False
            
    def handle_gmail_login(self, email: str, password: str) -> bool:
        """Handle Gmail login flow with popup window support"""
        try:
            # Store the main window handle
            main_window = self.driver.current_window_handle
            
            # Wait for Gmail login page (could be popup or redirect)
            time.sleep(3)
            
            # Check if we're on Google login page or if a popup opened
            current_url = self.driver.current_url
            
            # Check for popup windows first
            all_windows = self.driver.window_handles
            if len(all_windows) > 1:
                self.logger.info("Popup window detected, switching to it...")
                # Switch to the popup window
                for window in all_windows:
                    if window != main_window:
                        self.driver.switch_to.window(window)
                        break
                        
                # Wait for popup to load
                time.sleep(2)
                current_url = self.driver.current_url
                
            # If still not on Google login page, wait for redirect
            if "accounts.google.com" not in current_url:
                self.logger.info("Waiting for Google login page...")
                try:
                    WebDriverWait(self.driver, 10).until(
                        lambda driver: "accounts.google.com" in driver.current_url
                    )
                except TimeoutException:
                    self.logger.info("No redirect detected, checking current page...")
            
            # Wait for email input field
            email_selectors = [
                (By.ID, "identifierId"),
                (By.NAME, "identifier"),
                (By.XPATH, "//input[@type='email']")
            ]
            
            email_input = None
            for selector_type, selector_value in email_selectors:
                try:
                    email_input = WebDriverWait(self.driver, 5).until(
                        EC.presence_of_element_located((selector_type, selector_value))
                    )
                    break
                except TimeoutException:
                    continue
                    
            if not email_input:
                self.logger.error("Could not find email input field")
                return False
                
            # Enter email
            email_input.clear()
            email_input.send_keys(email)
            
            # Click next button
            next_selectors = [
                (By.ID, "identifierNext"),
                (By.XPATH, "//button[contains(text(), 'Next')]"),
                (By.XPATH, "//button[@type='submit']")
            ]
            
            next_button = None
            for selector_type, selector_value in next_selectors:
                try:
                    next_button = self.driver.find_element(selector_type, selector_value)
                    break
                except:
                    continue
                    
            if next_button:
                next_button.click()
            else:
                email_input.send_keys(Keys.RETURN)
            
            # Wait for password field
            password_selectors = [
                (By.NAME, "password"),
                (By.ID, "password"),
                (By.XPATH, "//input[@type='password']")
            ]
            
            password_input = None
            for selector_type, selector_value in password_selectors:
                try:
                    password_input = WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((selector_type, selector_value))
                    )
                    break
                except TimeoutException:
                    continue
                    
            if not password_input:
                self.logger.error("Could not find password input field")
                return False
                
            password_input.clear()
            password_input.send_keys(password)
            
            # Click next/submit
            password_next_selectors = [
                (By.ID, "passwordNext"),
                (By.XPATH, "//button[contains(text(), 'Next')]"),
                (By.XPATH, "//button[@type='submit']")
            ]
            
            password_next = None
            for selector_type, selector_value in password_next_selectors:
                try:
                    password_next = self.driver.find_element(selector_type, selector_value)
                    break
                except:
                    continue
                    
            if password_next:
                password_next.click()
            else:
                password_input.send_keys(Keys.RETURN)
            
            # Wait for redirect back to ChatGPT or success
            try:
                # If we're in a popup window, wait for it to close or redirect
                if len(self.driver.window_handles) > 1:
                    self.logger.info("Waiting for popup to close or redirect...")
                    
                    # Wait for popup to close or redirect to ChatGPT
                    WebDriverWait(self.driver, 30).until(
                        lambda driver: (
                            len(driver.window_handles) == 1 or  # Popup closed
                            "chat.openai.com" in driver.current_url or  # Redirected to ChatGPT
                            driver.find_elements(By.XPATH, "//textarea[contains(@placeholder, 'Message')]")
                        )
                    )
                    
                    # If popup closed, switch back to main window
                    if len(self.driver.window_handles) == 1:
                        self.driver.switch_to.window(main_window)
                        self.logger.info("Switched back to main window")
                        
                else:
                    # Regular redirect flow
                    WebDriverWait(self.driver, 30).until(
                        lambda driver: (
                            "chat.openai.com" in driver.current_url or
                            driver.find_elements(By.XPATH, "//textarea[contains(@placeholder, 'Message')]")
                        )
                    )
                
                # If we're not on ChatGPT yet, navigate there
                if "chat.openai.com" not in self.driver.current_url:
                    self.driver.get("https://chat.openai.com/")
                    time.sleep(3)
                
                # Wait for ChatGPT interface
                WebDriverWait(self.driver, 15).until(
                    EC.presence_of_element_located((By.XPATH, "//textarea[contains(@placeholder, 'Message')]"))
                )
                
                self.is_logged_in = True
                self.logger.info("Successfully logged into ChatGPT via Gmail")
                return True
                
            except TimeoutException:
                self.logger.error("Timeout waiting for ChatGPT interface after Gmail login")
                # Try to switch back to main window if we're still in popup
                try:
                    if len(self.driver.window_handles) > 1:
                        self.driver.switch_to.window(main_window)
                        self.logger.info("Switched back to main window after timeout")
                except:
                    pass
                return False
            
        except Exception as e:
            self.logger.error(f"Error during Gmail login: {e}")
            return False
            
    def handle_regular_login(self, password: str) -> bool:
        """Handle regular email/password login"""
        try:
            # Wait for password input
            password_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "password"))
            )
            password_input.clear()
            password_input.send_keys(password)
            
            # Click login
            login_submit = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            login_submit.click()
            
            # Wait for successful login (look for chat interface)
            WebDriverWait(self.driver, 30).until(
                EC.presence_of_element_located((By.XPATH, "//textarea[contains(@placeholder, 'Message')]"))
            )
            
            self.is_logged_in = True
            self.logger.info("Successfully logged into ChatGPT")
            return True
            
        except Exception as e:
            self.logger.error(f"Error during regular login: {e}")
            return False
            
    def generate_post(self, topic: str, custom_prompt: str = None) -> Optional[str]:
        """Generate a social media post for the given topic"""
        try:
            if not self.is_logged_in:
                self.logger.error("Not logged in to ChatGPT")
                return None
                
            # Navigate to chat if not already there
            if "chat.openai.com" not in self.driver.current_url:
                self.driver.get("https://chat.openai.com/")
                time.sleep(3)
                
            # Find the message input
            message_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//textarea[contains(@placeholder, 'Message')]"))
            )
            
            # Create the prompt
            if custom_prompt:
                prompt = custom_prompt.format(topic=topic)
            else:
                prompt = self.get_default_prompt(topic)
                
            # Clear and type the prompt
            message_input.clear()
            message_input.send_keys(prompt)
            
            # Send the message
            message_input.send_keys(Keys.RETURN)
            
            # Wait for response
            self.logger.info("Waiting for ChatGPT response...")
            time.sleep(10)  # Give time for response generation
            
            # Find the latest response
            response_elements = self.driver.find_elements(By.XPATH, "//div[contains(@class, 'markdown')]")
            
            if response_elements:
                latest_response = response_elements[-1]
                response_text = latest_response.text
                
                # Clean up the response
                cleaned_response = self.clean_response(response_text)
                self.logger.info("Successfully generated post")
                return cleaned_response
            else:
                self.logger.error("No response found from ChatGPT")
                return None
                
        except Exception as e:
            self.logger.error(f"Error generating post: {e}")
            return None
            
    def get_default_prompt(self, topic: str) -> str:
        """Get default prompt for social media post generation"""
        return f"""Create an engaging social media post about: {topic}

Requirements:
- Write in a conversational, engaging tone
- Keep it under 280 characters for Twitter compatibility
- Include relevant hashtags (2-3 max)
- Make it shareable and interesting
- Don't include any promotional language
- Focus on the most interesting aspect of the topic

Format the response as just the post content, no additional commentary."""
        
    def clean_response(self, response: str) -> str:
        """Clean up ChatGPT response"""
        # Remove any extra formatting or commentary
        lines = response.split('\n')
        cleaned_lines = []
        
        for line in lines:
            line = line.strip()
            if line and not line.startswith('Here') and not line.startswith('I\'ll'):
                cleaned_lines.append(line)
                
        return '\n'.join(cleaned_lines).strip()
        
    def is_available(self) -> bool:
        """Check if ChatGPT is available and logged in"""
        try:
            if not self.driver or not self.is_logged_in:
                return False
                
            # Check if we can access the chat interface
            self.driver.get("https://chat.openai.com/")
            time.sleep(2)
            
            message_input = self.driver.find_element(By.XPATH, "//textarea[contains(@placeholder, 'Message')]")
            return message_input.is_displayed()
            
        except Exception as e:
            self.logger.error(f"Error checking ChatGPT availability: {e}")
            return False
            
    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()
            self.driver = None
            self.is_logged_in = False
            self.logger.info("ChatGPT automation closed")
            
    def __del__(self):
        """Cleanup on destruction"""
        self.close()
