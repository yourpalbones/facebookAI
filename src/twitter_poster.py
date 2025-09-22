"""
Advanced Twitter posting with direct content loading
"""

import webbrowser
import urllib.parse
import logging
from typing import Optional

class TwitterPoster:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def post_to_twitter_with_content(self, post_content: str, image_path: Optional[str] = None) -> bool:
        """Post to Twitter with content pre-loaded"""
        try:
            # Copy content to clipboard first
            self._copy_to_clipboard(post_content)
            
            # Open Twitter home page (most reliable)
            webbrowser.open("https://twitter.com")
            
            # Show instructions
            self.show_twitter_instructions(post_content, image_path)
            
            return True
            
        except Exception as e:
            self.logger.error(f"Error opening Twitter with content: {e}")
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
            
    def _try_twitter_compose(self, post_content: str, image_path: Optional[str] = None) -> bool:
        """Try Twitter compose method"""
        try:
            encoded_content = urllib.parse.quote(post_content)
            compose_url = f"https://twitter.com/compose/tweet?text={encoded_content}"
            webbrowser.open(compose_url)
            return True
        except:
            return False
            
    def _try_twitter_intent(self, post_content: str, image_path: Optional[str] = None) -> bool:
        """Try Twitter intent method"""
        try:
            encoded_content = urllib.parse.quote(post_content)
            intent_url = f"https://twitter.com/intent/tweet?text={encoded_content}"
            webbrowser.open(intent_url)
            return True
        except:
            return False
            
    def _try_twitter_home(self, post_content: str, image_path: Optional[str] = None) -> bool:
        """Try Twitter home with clipboard fallback"""
        try:
            webbrowser.open("https://twitter.com")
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
            
    def show_twitter_instructions(self, post_content: str, image_path: Optional[str] = None):
        """Show instructions for Twitter posting"""
        import tkinter as tk
        from tkinter import messagebox
        
        instructions = f"""
Twitter has been opened and your content is copied to clipboard!

Your post content:
"{post_content[:100]}{'...' if len(post_content) > 100 else ''}"

Instructions:
1. Twitter should now be open in your browser
2. Look for the "What's happening?" box (usually at the top)
3. Click in the text box and paste your content (Ctrl+V)
4. If you have an image, click the image icon and upload it
5. Check the character count (should be under 280)
6. Click "Post" to publish

{"Note: You can also drag and drop your image file directly onto the Twitter compose box!" if image_path else ""}

Your content is ready to paste - just Ctrl+V and add your image!
        """
        
        # Create a simple dialog
        root = tk.Tk()
        root.withdraw()  # Hide the main window
        
        messagebox.showinfo("Twitter Ready!", instructions)
        
        root.destroy()
        
    def create_twitter_share_url(self, post_content: str, url: str = "") -> str:
        """Create a Twitter share URL with pre-filled content"""
        try:
            # Twitter share URL
            share_url = "https://twitter.com/intent/tweet"
            
            # Parameters
            params = {
                'text': post_content,
                'url': url if url else ""
            }
            
            # Build URL with parameters
            param_string = urllib.parse.urlencode(params)
            full_url = f"{share_url}?{param_string}"
            
            return full_url
            
        except Exception as e:
            self.logger.error(f"Error creating Twitter share URL: {e}")
            return "https://twitter.com/compose/tweet"
