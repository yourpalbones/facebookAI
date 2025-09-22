"""
Simple ChatGPT integration that uses your already-logged-in browser
"""

import webbrowser
import time
import logging
from typing import Optional
import urllib.parse

class SimpleChatGPT:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def generate_post(self, topic: str) -> Optional[str]:
        """Generate social media posts by opening ChatGPT in your browser"""
        try:
            # Create the enhanced prompt for ChatGPT
            prompt = f"""Create UNIQUE and engaging social media content about: {topic}

IMPORTANT: Don't just repeat the headline - create a completely original, creative take on this topic that will make people stop scrolling and engage!

Please provide:

1. FACEBOOK POST (optimized for Facebook):
- Hook first: Start with the funniest, wildest, or most surprising detail
- Keep it short: 1-3 sentences max, easy to read at a glance
- Conversational tone: Write like you're joking with friends, not reporting news
- Engagement prompt: End with a question or challenge to spark comments
- Hashtags: 1-3 max, broad but relevant (#NFL, #Movies, #Gaming)
- Emojis: Use a couple for flavor, not a flood
- Think: community hangout vibe - fun headline + convo starter
- Be creative: Add humor, personal takes, or unexpected angles

2. TWITTER POST (optimized for Twitter):
- Punchy & quick: Under 280 characters, make every word count
- Strong hook: Start with shock, humor, or sarcasm to stop scrolling
- Timely & witty: React fast to trending content with humor
- Minimal hashtags: 1-2 max, trending or hyper-relevant
- Tag accounts: Teams, actors, celebs, or brands when relevant to boost reach
- Think: punchline machine - quick, witty hit
- Be different: Don't just summarize - add your own spin or joke

3. GENERATE A REALISTIC CARTOON IMAGE:
- Create a realistic cartoon-style image that would accompany this post
- Focus on the main subject/theme but with a creative twist
- Keep it family-friendly and engaging
- Make it colorful and eye-catching for social media
- Meme-style or funny visual that boosts engagement
- Make it unique and shareable

Format your response exactly like this:

FACEBOOK:
[Your unique Facebook post here]

TWITTER:
[Your unique Twitter post here]

IMAGE:
[Generate a realistic cartoon image of...]

After providing the text content, please generate the image using your image generation capabilities."""
            
            # URL encode the prompt
            encoded_prompt = urllib.parse.quote(prompt)
            
            # Create ChatGPT URL with the prompt
            chatgpt_url = f"https://chat.openai.com/?q={encoded_prompt}"
            
            self.logger.info("Opening ChatGPT in your browser...")
            
            # Open ChatGPT in your default browser
            webbrowser.open(chatgpt_url)
            
            # Show instructions to the user
            self.show_instructions(topic, prompt)
            
            return None  # We can't automatically get the response, user needs to copy it
            
        except Exception as e:
            self.logger.error(f"Error opening ChatGPT: {e}")
            return None
            
    def show_instructions(self, topic: str, prompt: str):
        """Show instructions to the user"""
        import tkinter as tk
        from tkinter import messagebox
        
        instructions = f"""
ChatGPT has been opened in your browser with the following request:

Topic: {topic}

Instructions:
1. ChatGPT should already be logged in (if not, log in with your Gmail)
2. The prompt has been pre-filled for you
3. Wait for ChatGPT to generate the content AND image
4. Copy the text content (Facebook and Twitter sections)
5. Download the generated image
6. Come back to this application and paste the text content
7. Add the downloaded image using "Select Image"

The response will include:
- FACEBOOK: Hook-first, conversational post with engagement prompt
- TWITTER: Punchy, witty post with strong hook and minimal hashtags
- IMAGE: ChatGPT will generate a realistic cartoon/meme-style image

Copy the text content and download the image, then add both to the application.
        """
        
        # Create a simple dialog
        root = tk.Tk()
        root.withdraw()  # Hide the main window
        
        messagebox.showinfo("ChatGPT Instructions", instructions)
        
        root.destroy()
        
    def is_available(self) -> bool:
        """Check if ChatGPT is available (always true for this method)"""
        return True
        
    def close(self):
        """No cleanup needed for this method"""
        pass
