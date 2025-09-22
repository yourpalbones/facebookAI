"""
Clipboard management and Facebook manual posting workflow
"""

import tkinter as tk
from tkinter import messagebox
import webbrowser
import subprocess
import platform
import logging
from typing import Optional

class ClipboardManager:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def copy_to_clipboard(self, text: str) -> bool:
        """Copy text to system clipboard"""
        try:
            # Create a temporary tkinter root window for clipboard access
            root = tk.Tk()
            root.withdraw()  # Hide the window
            
            # Clear clipboard and set new content
            root.clipboard_clear()
            root.clipboard_append(text)
            root.update()  # Required for clipboard to work
            
            # Keep clipboard content after window is destroyed
            root.clipboard_append("")  # This ensures clipboard persists
            root.destroy()
            
            self.logger.info("Text copied to clipboard successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Error copying to clipboard: {e}")
            return False
            
    def open_facebook(self) -> bool:
        """Open Facebook in default browser"""
        try:
            webbrowser.open("https://www.facebook.com")
            self.logger.info("Facebook opened in browser")
            return True
            
        except Exception as e:
            self.logger.error(f"Error opening Facebook: {e}")
            return False
            
    def copy_and_open_facebook(self, post_content: str) -> bool:
        """Copy post to clipboard and open Facebook"""
        try:
            # Copy to clipboard
            if not self.copy_to_clipboard(post_content):
                return False
                
            # Open Facebook
            if not self.open_facebook():
                return False
                
            # Show notification
            self.show_facebook_notification()
            
            return True
            
        except Exception as e:
            self.logger.error(f"Error in copy and open Facebook workflow: {e}")
            return False
            
    def show_facebook_notification(self):
        """Show notification about Facebook posting"""
        try:
            # Create a simple notification window
            root = tk.Tk()
            root.withdraw()  # Hide main window
            
            messagebox.showinfo(
                "Post Copied!",
                "Your post has been copied to clipboard!\n\n"
                "Facebook is now open in your browser.\n"
                "Choose your page/profile and paste the content to post."
            )
            
            root.destroy()
            
        except Exception as e:
            self.logger.error(f"Error showing notification: {e}")
            
    def get_clipboard_content(self) -> Optional[str]:
        """Get current clipboard content"""
        try:
            root = tk.Tk()
            root.withdraw()
            
            clipboard_content = root.clipboard_get()
            root.destroy()
            
            return clipboard_content
            
        except Exception as e:
            self.logger.error(f"Error getting clipboard content: {e}")
            return None
            
    def clear_clipboard(self) -> bool:
        """Clear clipboard content"""
        try:
            root = tk.Tk()
            root.withdraw()
            root.clipboard_clear()
            root.destroy()
            
            self.logger.info("Clipboard cleared")
            return True
            
        except Exception as e:
            self.logger.error(f"Error clearing clipboard: {e}")
            return False
