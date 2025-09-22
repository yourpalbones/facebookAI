"""
Advanced Facebook posting with direct content loading
"""

import webbrowser
import urllib.parse
import time
import logging
from typing import Optional, Dict

class FacebookPoster:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def post_to_facebook_with_content(self, post_content: str, image_path: Optional[str] = None) -> bool:
        """Post to Facebook with content pre-loaded"""
        try:
            # Copy content to clipboard first
            self._copy_to_clipboard(post_content)
            
            # Open Facebook home page (most reliable)
            webbrowser.open("https://www.facebook.com")
            
            # Show instructions
            self.show_facebook_instructions(post_content, image_path)
            
            return True
            
        except Exception as e:
            self.logger.error(f"Error opening Facebook with content: {e}")
            return False
            
    def _copy_to_clipboard(self, text: str) -> bool:
        """Copy text to clipboard"""
        try:
            import tkinter as tk
            root = tk.Tk()
            root.withdraw()
            root.clipboard_clear()
            root.clipboard_append(text)
            root.update()
            root.destroy()
            return True
        except:
            return False
            
    def _try_facebook_composer(self, post_content: str, image_path: Optional[str] = None) -> bool:
        """Try Facebook composer method"""
        try:
            encoded_content = urllib.parse.quote(post_content)
            composer_url = f"https://www.facebook.com/composer/?text={encoded_content}"
            webbrowser.open(composer_url)
            return True
        except:
            return False
            
    def _try_facebook_share(self, post_content: str, image_path: Optional[str] = None) -> bool:
        """Try Facebook share method"""
        try:
            encoded_content = urllib.parse.quote(post_content)
            share_url = f"https://www.facebook.com/sharer/sharer.php?quote={encoded_content}"
            webbrowser.open(share_url)
            return True
        except:
            return False
            
    def _try_facebook_home(self, post_content: str, image_path: Optional[str] = None) -> bool:
        """Try Facebook home with clipboard fallback"""
        try:
            webbrowser.open("https://www.facebook.com")
            # Copy content to clipboard as fallback
            import tkinter as tk
            root = tk.Tk()
            root.withdraw()
            root.clipboard_clear()
            root.clipboard_append(post_content)
            root.update()
            root.destroy()
            return True
        except:
            return False
            
    def show_facebook_instructions(self, post_content: str, image_path: Optional[str] = None):
        """Show instructions for Facebook posting"""
        import tkinter as tk
        from tkinter import messagebox
        
        instructions = f"""
Facebook has been opened and your content is copied to clipboard!

Your post content:
"{post_content[:100]}{'...' if len(post_content) > 100 else ''}"

Instructions:
1. Facebook should now be open in your browser
2. Look for the "What's on your mind?" box (usually at the top)
3. Click in the text box and paste your content (Ctrl+V)
4. If you have an image, click "Photo/Video" and upload it
5. Select your page/profile to post from
6. Click "Post" to publish

{"Note: You can also drag and drop your image file directly onto the Facebook post box!" if image_path else ""}

Your content is ready to paste - just Ctrl+V and add your image!
        """
        
        # Create a simple dialog
        root = tk.Tk()
        root.withdraw()  # Hide the main window
        
        messagebox.showinfo("Facebook Ready!", instructions)
        
        root.destroy()
        
    def create_facebook_share_url(self, post_content: str, url: str = "") -> str:
        """Create a Facebook share URL with pre-filled content"""
        try:
            # Facebook share dialog URL
            share_url = "https://www.facebook.com/sharer/sharer.php"
            
            # Parameters
            params = {
                'u': url if url else "https://www.facebook.com",
                'quote': post_content
            }
            
            # Build URL with parameters
            param_string = urllib.parse.urlencode(params)
            full_url = f"{share_url}?{param_string}"
            
            return full_url
            
        except Exception as e:
            self.logger.error(f"Error creating Facebook share URL: {e}")
            return "https://www.facebook.com"
            
    def open_facebook_composer(self, post_content: str) -> bool:
        """Open Facebook composer with content"""
        try:
            # Try the composer URL first
            composer_url = f"https://www.facebook.com/composer/?text={urllib.parse.quote(post_content)}"
            
            self.logger.info("Opening Facebook composer...")
            webbrowser.open(composer_url)
            
            return True
            
        except Exception as e:
            self.logger.error(f"Error opening Facebook composer: {e}")
            return False
