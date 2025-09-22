#!/usr/bin/env python3
"""
Social Media Content Manager
A Windows desktop application for managing social media content creation and posting
using free methods only.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import json
import os
from datetime import datetime
import logging

from src.web_scraper import WebScraper
from src.simple_chatgpt import SimpleChatGPT
from src.facebook_api import FacebookAPI
from src.settings_manager import SettingsManager
from src.ui_components import ContentManagerUI
from src.clipboard_manager import ClipboardManager
from src.error_handler import ErrorHandler

class SocialMediaManager:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Social Media Content Manager")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize components
        self.error_handler = ErrorHandler()
        self.settings_manager = SettingsManager()
        self.web_scraper = WebScraper()
        self.chatgpt_automation = SimpleChatGPT()
        self.facebook_api = FacebookAPI()
        self.clipboard_manager = ClipboardManager()
        
        # Setup logging
        self.setup_logging()
        
        # Initialize UI
        self.ui = ContentManagerUI(self.root, self)
        
        # Load settings
        self.settings_manager.load_settings()
        
    def setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('social_media_manager.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def run(self):
        """Start the application"""
        self.logger.info("Starting Social Media Content Manager")
        self.root.mainloop()
        
    def refresh_topics(self):
        """Refresh trending topics in a separate thread"""
        def refresh_worker():
            try:
                self.ui.update_status("Scraping trending topics with time-based filtering...")
                self.ui.topics_status_label.config(text="Scraping content...")
                
                topics = self.web_scraper.scrape_all_sources()
                
                self.root.after(0, lambda: self.ui.update_topics(topics))
                self.root.after(0, lambda: self.ui.update_status("Topics refreshed successfully"))
                
            except Exception as e:
                self.error_handler.handle_web_scraping_error(e, "all_sources")
                self.logger.error(f"Error refreshing topics: {e}")
                self.root.after(0, lambda: self.ui.update_status(f"Error: {str(e)}"))
                self.root.after(0, lambda: self.ui.topics_status_label.config(text="Error loading topics"))
                
        threading.Thread(target=refresh_worker, daemon=True).start()
        
    def create_post(self, topic):
        """Create a post using ChatGPT (opens in browser)"""
        def create_post_worker():
            try:
                self.ui.update_status("Opening ChatGPT in your browser...")
                
                # Format topic for ChatGPT
                topic_text = f"{topic['title']} (Source: {topic['source']}, Posted: {topic.get('hours_ago', 0):.1f} hours ago)"
                
                # Open ChatGPT with the topic
                self.chatgpt_automation.generate_post(topic_text)
                
                self.root.after(0, lambda: self.ui.update_status("ChatGPT opened! Copy the generated post and paste it in the preview area."))
                    
            except Exception as e:
                self.error_handler.handle_chatgpt_error(e, "generate_post", "post_generation")
                self.logger.error(f"Error creating post: {e}")
                self.root.after(0, lambda: self.ui.update_status(f"Error: {str(e)}"))
                
        threading.Thread(target=create_post_worker, daemon=True).start()
        
    def post_to_facebook(self, content, image_path=None):
        """Post content to Facebook"""
        def post_worker():
            try:
                self.ui.update_status("Posting to Facebook...")
                result = self.facebook_api.post_content(content, image_path)
                if result:
                    self.root.after(0, lambda: self.ui.update_status("Posted to Facebook successfully"))
                else:
                    self.root.after(0, lambda: self.ui.update_status("Failed to post to Facebook"))
            except Exception as e:
                self.logger.error(f"Error posting to Facebook: {e}")
                self.root.after(0, lambda: self.ui.update_status(f"Error: {str(e)}"))
                
        threading.Thread(target=post_worker, daemon=True).start()

if __name__ == "__main__":
    app = SocialMediaManager()
    app.run()
