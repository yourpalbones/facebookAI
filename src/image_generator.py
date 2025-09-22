"""
Image generator for creating cartoon images using DALL-E
"""

import webbrowser
import urllib.parse
import logging
from typing import Optional

class ImageGenerator:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def generate_image(self, description: str) -> Optional[str]:
        """Generate an image using DALL-E by opening it in the browser"""
        try:
            if not description:
                self.logger.warning("No image description provided")
                return None
            
            # Enhance the description for cartoon style
            enhanced_description = f"Realistic cartoon style illustration: {description}. High quality, colorful, engaging, family-friendly, social media post image."
            
            # URL encode the description
            encoded_description = urllib.parse.quote(enhanced_description)
            
            # Create DALL-E URL
            dalle_url = f"https://chat.openai.com/?q=Create%20an%20image:%20{encoded_description}"
            
            self.logger.info("Opening DALL-E in your browser...")
            
            # Open DALL-E in your default browser
            webbrowser.open(dalle_url)
            
            # Show instructions to the user
            self.show_image_instructions(description)
            
            return None  # We can't automatically get the image, user needs to download it
            
        except Exception as e:
            self.logger.error(f"Error opening DALL-E: {e}")
            return None
            
    def show_image_instructions(self, description: str):
        """Show instructions for image generation"""
        import tkinter as tk
        from tkinter import messagebox
        
        instructions = f"""
DALL-E has been opened in your browser to generate an image.

Image Description: {description}

Instructions:
1. DALL-E should already be logged in (if not, log in with your Gmail)
2. The image description has been pre-filled
3. Wait for DALL-E to generate the image
4. Download the generated image to your computer
5. Come back to this application and click "Select Image" to add it to your post

The generated image will be a realistic cartoon-style illustration perfect for social media posts.
        """
        
        # Create a simple dialog
        root = tk.Tk()
        root.withdraw()  # Hide the main window
        
        messagebox.showinfo("DALL-E Image Generation", instructions)
        
        root.destroy()
        
    def is_available(self) -> bool:
        """Check if DALL-E is available (always true for this method)"""
        return True
