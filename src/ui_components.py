"""
UI Components for Social Media Content Manager
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from PIL import Image, ImageTk
import os
import threading
from typing import List, Dict, Optional
from datetime import datetime
from src.clipboard_manager import ClipboardManager
from src.content_parser import ContentParser
from src.image_generator import ImageGenerator
from src.facebook_poster import FacebookPoster
from src.twitter_poster import TwitterPoster

class ContentManagerUI:
    def __init__(self, root, app):
        self.root = root
        self.app = app
        self.current_topics = []
        self.current_post = ""
        self.selected_image = None
        self.clipboard_manager = ClipboardManager()
        self.content_parser = ContentParser()
        self.image_generator = ImageGenerator()
        self.facebook_poster = FacebookPoster()
        self.twitter_poster = TwitterPoster()
        self.search_filter = ""
        self.parsed_content = {}
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the main UI"""
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Social Media Content Manager", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 10))
        
        # Search and filter controls
        self.setup_search_controls(main_frame)
        
        # Left panel - Topics
        self.setup_topics_panel(main_frame)
        
        # Right panel - Post creation and preview
        self.setup_post_panel(main_frame)
        
        # Bottom panel - Status and controls
        self.setup_control_panel(main_frame)
        
    def setup_search_controls(self, parent):
        """Setup search and filter controls"""
        search_frame = ttk.Frame(parent)
        search_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Search box
        ttk.Label(search_frame, text="Search/Filter:").grid(row=0, column=0, padx=(0, 5))
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.on_search_change)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.grid(row=0, column=1, padx=(0, 10))
        
        # Refresh button
        refresh_btn = ttk.Button(search_frame, text="Refresh Topics", 
                                command=self.app.refresh_topics)
        refresh_btn.grid(row=0, column=2, padx=(0, 10))
        
        # Status label
        self.topics_status_label = ttk.Label(search_frame, text="Ready to load topics")
        self.topics_status_label.grid(row=0, column=3, padx=(10, 0))
        
        search_frame.columnconfigure(1, weight=1)
        
        # Menu bar
        self.setup_menu()
        
    def setup_topics_panel(self, parent):
        """Setup the topics panel with enhanced display"""
        topics_frame = ttk.LabelFrame(parent, text="Trending Topics (100 Latest)", padding="10")
        topics_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Topics list with enhanced display
        self.topics_listbox = tk.Listbox(topics_frame, height=20, width=80, font=('Arial', 9))
        self.topics_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar for topics
        topics_scrollbar = ttk.Scrollbar(topics_frame, orient=tk.VERTICAL, 
                                        command=self.topics_listbox.yview)
        topics_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.topics_listbox.configure(yscrollcommand=topics_scrollbar.set)
        
        # Topics buttons
        topics_btn_frame = ttk.Frame(topics_frame)
        topics_btn_frame.grid(row=1, column=0, columnspan=2, pady=(10, 0), sticky=(tk.W, tk.E))
        
        create_post_btn = ttk.Button(topics_btn_frame, text="Create Post", 
                                    command=self.create_post_from_selection)
        create_post_btn.grid(row=0, column=0, padx=(0, 5))
        
        find_alt_btn = ttk.Button(topics_btn_frame, text="Find Alternative", 
                                 command=self.find_alternative_topic)
        find_alt_btn.grid(row=0, column=1, padx=5)
        
        # Configure grid weights
        topics_frame.columnconfigure(0, weight=1)
        topics_frame.rowconfigure(0, weight=1)
        
    def setup_post_panel(self, parent):
        """Setup the post creation and preview panel"""
        post_frame = ttk.LabelFrame(parent, text="Post Creation & Preview", padding="10")
        post_frame.grid(row=2, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Create notebook for Facebook and Twitter tabs
        self.post_notebook = ttk.Notebook(post_frame)
        self.post_notebook.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Facebook tab
        facebook_frame = ttk.Frame(self.post_notebook)
        self.post_notebook.add(facebook_frame, text="Facebook")
        
        ttk.Label(facebook_frame, text="Facebook Post:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.facebook_preview = scrolledtext.ScrolledText(facebook_frame, height=6, width=50)
        self.facebook_preview.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Twitter tab
        twitter_frame = ttk.Frame(self.post_notebook)
        self.post_notebook.add(twitter_frame, text="Twitter")
        
        ttk.Label(twitter_frame, text="Twitter Post:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.twitter_preview = scrolledtext.ScrolledText(twitter_frame, height=6, width=50)
        self.twitter_preview.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Configure grid weights for both frames
        facebook_frame.columnconfigure(0, weight=1)
        facebook_frame.rowconfigure(1, weight=1)
        twitter_frame.columnconfigure(0, weight=1)
        twitter_frame.rowconfigure(1, weight=1)
        
        # Image selection
        image_frame = ttk.LabelFrame(post_frame, text="Image", padding="5")
        image_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.image_label = ttk.Label(image_frame, text="No image selected")
        self.image_label.grid(row=0, column=0, padx=(0, 10))
        
        select_image_btn = ttk.Button(image_frame, text="Select Image", 
                                     command=self.select_image)
        select_image_btn.grid(row=0, column=1, padx=5)
        
        remove_image_btn = ttk.Button(image_frame, text="Remove", 
                                     command=self.remove_image)
        remove_image_btn.grid(row=0, column=2, padx=5)
        
        # Post buttons
        post_btn_frame = ttk.Frame(post_frame)
        post_btn_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0))
        
        copy_facebook_btn = ttk.Button(post_btn_frame, text="Copy Facebook Post", 
                                      command=self.copy_facebook_post)
        copy_facebook_btn.grid(row=0, column=0, padx=(0, 5))
        
        post_facebook_btn = ttk.Button(post_btn_frame, text="Post to Facebook", 
                                      command=self.post_to_facebook)
        post_facebook_btn.grid(row=0, column=1, padx=5)
        
        copy_twitter_btn = ttk.Button(post_btn_frame, text="Copy Twitter Post", 
                                     command=self.copy_twitter_post)
        copy_twitter_btn.grid(row=0, column=2, padx=5)
        
        post_twitter_btn = ttk.Button(post_btn_frame, text="Post to Twitter", 
                                     command=self.post_to_twitter)
        post_twitter_btn.grid(row=0, column=3, padx=5)
        
        save_draft_btn = ttk.Button(post_btn_frame, text="Save Draft", 
                                   command=self.save_draft)
        save_draft_btn.grid(row=1, column=0, padx=5, pady=(5, 0))
        
        # Configure grid weights
        post_frame.columnconfigure(0, weight=1)
        post_frame.rowconfigure(1, weight=1)
        
    def setup_control_panel(self, parent):
        """Setup the control panel"""
        control_frame = ttk.Frame(parent)
        control_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(20, 0))
        
        # Status label
        self.status_label = ttk.Label(control_frame, text="Ready", 
                                     font=('Arial', 10))
        self.status_label.grid(row=0, column=0, sticky=tk.W)
        
        # Settings button
        settings_btn = ttk.Button(control_frame, text="Settings", 
                                 command=self.open_settings)
        settings_btn.grid(row=0, column=1, padx=(20, 0))
        
        # Configure grid weights
        control_frame.columnconfigure(0, weight=1)
        
    def setup_menu(self):
        """Setup the menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Settings", command=self.open_settings)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Refresh Topics", command=self.app.refresh_topics)
        tools_menu.add_command(label="Test ChatGPT", command=self.test_chatgpt)
        tools_menu.add_command(label="Test Facebook", command=self.test_facebook)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        
    def update_topics(self, topics: List[Dict]):
        """Update the topics list with enhanced display"""
        self.current_topics = topics
        self.topics_listbox.delete(0, tk.END)
        
        for i, topic in enumerate(topics):
            # Format display text with timestamp and engagement score
            title = topic['title']
            if len(title) > 50:
                title = title[:47] + "..."
                
            hours_ago = topic.get('hours_ago', 0)
            engagement_score = topic.get('engagement_score', 0)
            source = topic.get('source', 'Unknown')
            
            # Format time display
            if hours_ago < 1:
                time_display = f"{int(hours_ago * 60)}m ago"
            elif hours_ago < 24:
                time_display = f"{int(hours_ago)}h ago"
            else:
                time_display = f"{int(hours_ago / 24)}d ago"
                
            display_text = f"{i+1:2d}. [{time_display:>6}] [{engagement_score:3d}pts] {source:>12} | {title}"
            self.topics_listbox.insert(tk.END, display_text)
            
        self.topics_status_label.config(text=f"Loaded {len(topics)} topics")
            
    def update_post_preview(self, content: str):
        """Update the post preview with parsed content"""
        self.current_post = content
        
        # Parse the content
        self.parsed_content = self.content_parser.parse_chatgpt_response(content)
        
        # Update Facebook preview
        self.facebook_preview.delete(1.0, tk.END)
        self.facebook_preview.insert(1.0, self.parsed_content.get('facebook', ''))
        
        # Update Twitter preview
        self.twitter_preview.delete(1.0, tk.END)
        self.twitter_preview.insert(1.0, self.parsed_content.get('twitter', ''))
        
        # If there's an image description, show it
        if self.parsed_content.get('image_description'):
            self.image_label.config(text=f"Image: {self.parsed_content['image_description'][:50]}...")
        
    def update_status(self, message: str):
        """Update the status label"""
        self.status_label.config(text=message)
        self.root.update_idletasks()
        
    def create_post_from_selection(self):
        """Create a post from the selected topic"""
        selection = self.topics_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a topic first.")
            return
            
        topic_index = selection[0]
        if topic_index < len(self.current_topics):
            topic = self.current_topics[topic_index]
            self.app.create_post(topic)
            
    def find_alternative_topic(self):
        """Find alternative topic (placeholder)"""
        messagebox.showinfo("Alternative Topic", "This feature will suggest alternative topics based on the selected one.")
        
    def select_image(self):
        """Select an image for the post"""
        filetypes = [
            ("Image files", "*.jpg *.jpeg *.png *.gif *.bmp"),
            ("All files", "*.*")
        ]
        
        filename = filedialog.askopenfilename(
            title="Select Image",
            filetypes=filetypes
        )
        
        if filename:
            self.selected_image = filename
            # Display image info
            image_name = os.path.basename(filename)
            self.image_label.config(text=f"Image: {image_name}")
            
    def remove_image(self):
        """Remove the selected image"""
        self.selected_image = None
        self.image_label.config(text="No image selected")
        
        
    def copy_facebook_post(self):
        """Copy Facebook post to clipboard"""
        facebook_content = self.facebook_preview.get(1.0, tk.END).strip()
        if not facebook_content:
            messagebox.showwarning("No Facebook Post", "Please create a post first.")
            return
            
        if self.clipboard_manager.copy_to_clipboard(facebook_content):
            messagebox.showinfo("Copied!", "Facebook post copied to clipboard!")
        else:
            messagebox.showerror("Error", "Failed to copy Facebook post.")
            
    def copy_twitter_post(self):
        """Copy Twitter post to clipboard"""
        twitter_content = self.twitter_preview.get(1.0, tk.END).strip()
        if not twitter_content:
            messagebox.showwarning("No Twitter Post", "Please create a post first.")
            return
            
        if self.clipboard_manager.copy_to_clipboard(twitter_content):
            messagebox.showinfo("Copied!", "Twitter post copied to clipboard!")
        else:
            messagebox.showerror("Error", "Failed to copy Twitter post.")
            
    def post_to_facebook(self):
        """Post to Facebook with content pre-loaded"""
        facebook_content = self.facebook_preview.get(1.0, tk.END).strip()
        if not facebook_content:
            messagebox.showwarning("No Facebook Post", "Please create a post first.")
            return
            
        # Get image path if available
        image_path = self.selected_image if self.selected_image else None
        
        if self.facebook_poster.post_to_facebook_with_content(facebook_content, image_path):
            # Success message is shown by facebook_poster
            pass
        else:
            messagebox.showerror("Error", "Failed to open Facebook with content.")
            
    def post_to_twitter(self):
        """Post to Twitter with content pre-loaded"""
        twitter_content = self.twitter_preview.get(1.0, tk.END).strip()
        if not twitter_content:
            messagebox.showwarning("No Twitter Post", "Please create a post first.")
            return
            
        # Get image path if available
        image_path = self.selected_image if self.selected_image else None
        
        if self.twitter_poster.post_to_twitter_with_content(twitter_content, image_path):
            # Success message is shown by twitter_poster
            pass
        else:
            messagebox.showerror("Error", "Failed to open Twitter with content.")
            
    def on_search_change(self, *args):
        """Handle search filter changes"""
        self.search_filter = self.search_var.get().lower()
        self.filter_topics()
        
    def filter_topics(self):
        """Filter topics based on search term"""
        if not self.search_filter:
            # Show all topics
            self.update_topics(self.current_topics)
            return
            
        filtered_topics = []
        for topic in self.current_topics:
            title_lower = topic['title'].lower()
            source_lower = topic.get('source', '').lower()
            category_lower = topic.get('category', '').lower()
            
            if (self.search_filter in title_lower or 
                self.search_filter in source_lower or 
                self.search_filter in category_lower):
                filtered_topics.append(topic)
                
        self.update_topics(filtered_topics)
            
    def save_draft(self):
        """Save post as draft"""
        if not self.current_post:
            messagebox.showwarning("No Post", "No post content to save.")
            return
            
        filename = filedialog.asksaveasfilename(
            title="Save Draft",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(f"Draft Post - {self.get_current_topic_title()}\n")
                    f.write("=" * 50 + "\n")
                    f.write(self.current_post)
                    if self.selected_image:
                        f.write(f"\n\nImage: {self.selected_image}")
                        
                messagebox.showinfo("Draft Saved", f"Draft saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save draft: {e}")
                
    def get_current_topic_title(self) -> str:
        """Get the title of the currently selected topic"""
        selection = self.topics_listbox.curselection()
        if selection and selection[0] < len(self.current_topics):
            return self.current_topics[selection[0]]['title']
        return "Unknown Topic"
        
    def open_settings(self):
        """Open settings dialog"""
        SettingsDialog(self.root, self.app)
        
    def test_chatgpt(self):
        """Test ChatGPT connection"""
        def test_worker():
            try:
                self.update_status("Testing ChatGPT connection...")
                # Test login with stored credentials
                email = self.app.settings_manager.get_setting('chatgpt', 'email')
                password = self.app.settings_manager.get_setting('chatgpt', 'password')
                
                if not email or not password:
                    self.root.after(0, lambda: messagebox.showwarning("No Credentials", 
                                                                     "Please set ChatGPT credentials in settings."))
                    return
                    
                success = self.app.chatgpt_automation.login(email, password)
                if success:
                    self.root.after(0, lambda: messagebox.showinfo("Success", "ChatGPT connection successful!"))
                else:
                    self.root.after(0, lambda: messagebox.showerror("Error", "ChatGPT connection failed."))
                    
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", f"ChatGPT test failed: {e}"))
            finally:
                self.root.after(0, lambda: self.update_status("Ready"))
                
        threading.Thread(target=test_worker, daemon=True).start()
        
    def test_facebook(self):
        """Test Facebook API connection"""
        def test_worker():
            try:
                self.update_status("Testing Facebook connection...")
                access_token = self.app.settings_manager.get_setting('facebook', 'access_token')
                page_id = self.app.settings_manager.get_setting('facebook', 'page_id')
                
                if not access_token or not page_id:
                    self.root.after(0, lambda: messagebox.showwarning("No Credentials", 
                                                                     "Please set Facebook credentials in settings."))
                    return
                    
                self.app.facebook_api.set_credentials(access_token, page_id)
                success = self.app.facebook_api.test_connection()
                
                if success:
                    self.root.after(0, lambda: messagebox.showinfo("Success", "Facebook connection successful!"))
                else:
                    self.root.after(0, lambda: messagebox.showerror("Error", "Facebook connection failed."))
                    
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Facebook test failed: {e}"))
            finally:
                self.root.after(0, lambda: self.update_status("Ready"))
                
        threading.Thread(target=test_worker, daemon=True).start()
        
    def show_about(self):
        """Show about dialog"""
        about_text = """
Social Media Content Manager v1.0

A Windows desktop application for managing social media content creation and posting using free methods only.

Features:
- Web scrape trending topics from free public sources
- Generate posts using ChatGPT web interface automation
- Post directly to Facebook via Graph API
- Manual approval before posting
- Image attachment support

Developed with Python, tkinter, Selenium, and BeautifulSoup.
        """
        messagebox.showinfo("About", about_text)


class SettingsDialog:
    def __init__(self, parent, app):
        self.app = app
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Settings")
        self.dialog.geometry("500x600")
        self.dialog.resizable(False, False)
        
        # Center the dialog
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.setup_ui()
        self.load_settings()
        
    def setup_ui(self):
        """Setup the settings dialog UI"""
        # Create notebook for tabs
        notebook = ttk.Notebook(self.dialog)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # ChatGPT tab
        self.setup_chatgpt_tab(notebook)
        
        # Facebook tab
        self.setup_facebook_tab(notebook)
        
        # Scraping tab
        self.setup_scraping_tab(notebook)
        
        # Buttons
        btn_frame = ttk.Frame(self.dialog)
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        save_btn = ttk.Button(btn_frame, text="Save", command=self.save_settings)
        save_btn.pack(side=tk.RIGHT, padx=(5, 0))
        
        cancel_btn = ttk.Button(btn_frame, text="Cancel", command=self.dialog.destroy)
        cancel_btn.pack(side=tk.RIGHT)
        
    def setup_chatgpt_tab(self, notebook):
        """Setup ChatGPT settings tab"""
        chatgpt_frame = ttk.Frame(notebook)
        notebook.add(chatgpt_frame, text="ChatGPT")
        
        # Email
        ttk.Label(chatgpt_frame, text="Email:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.chatgpt_email = ttk.Entry(chatgpt_frame, width=40)
        self.chatgpt_email.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Password
        ttk.Label(chatgpt_frame, text="Password:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.chatgpt_password = ttk.Entry(chatgpt_frame, width=40, show="*")
        self.chatgpt_password.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Auto login
        self.chatgpt_auto_login = tk.BooleanVar()
        ttk.Checkbutton(chatgpt_frame, text="Auto login on startup", 
                       variable=self.chatgpt_auto_login).grid(row=2, column=0, columnspan=2, 
                                                             sticky=tk.W, pady=5)
        
        # Test button
        ttk.Button(chatgpt_frame, text="Test Connection", 
                  command=self.test_chatgpt).grid(row=3, column=0, columnspan=2, pady=10)
        
        chatgpt_frame.columnconfigure(1, weight=1)
        
    def setup_facebook_tab(self, notebook):
        """Setup Facebook settings tab"""
        facebook_frame = ttk.Frame(notebook)
        notebook.add(facebook_frame, text="Facebook")
        
        # Access Token
        ttk.Label(facebook_frame, text="Access Token:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.facebook_token = ttk.Entry(facebook_frame, width=40, show="*")
        self.facebook_token.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Page ID
        ttk.Label(facebook_frame, text="Page ID:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.facebook_page_id = ttk.Entry(facebook_frame, width=40)
        self.facebook_page_id.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # App ID
        ttk.Label(facebook_frame, text="App ID:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.facebook_app_id = ttk.Entry(facebook_frame, width=40)
        self.facebook_app_id.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # App Secret
        ttk.Label(facebook_frame, text="App Secret:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.facebook_app_secret = ttk.Entry(facebook_frame, width=40, show="*")
        self.facebook_app_secret.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        # Test button
        ttk.Button(facebook_frame, text="Test Connection", 
                  command=self.test_facebook).grid(row=4, column=0, columnspan=2, pady=10)
        
        facebook_frame.columnconfigure(1, weight=1)
        
    def setup_scraping_tab(self, notebook):
        """Setup scraping settings tab"""
        scraping_frame = ttk.Frame(notebook)
        notebook.add(scraping_frame, text="Scraping")
        
        # Refresh interval
        ttk.Label(scraping_frame, text="Refresh Interval (minutes):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.refresh_interval = ttk.Spinbox(scraping_frame, from_=5, to=120, width=10)
        self.refresh_interval.grid(row=0, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Max topics
        ttk.Label(scraping_frame, text="Max Topics:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.max_topics = ttk.Spinbox(scraping_frame, from_=5, to=20, width=10)
        self.max_topics.grid(row=1, column=1, sticky=tk.W, pady=5, padx=(10, 0))
        
        # Sources
        ttk.Label(scraping_frame, text="Sources:").grid(row=2, column=0, sticky=(tk.W, tk.N), pady=5)
        
        sources_frame = ttk.Frame(scraping_frame)
        sources_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        
        self.source_vars = {}
        sources = ['reddit', 'espn', 'imdb', 'gaming', 'entertainment', 'google_trends']
        
        for i, source in enumerate(sources):
            var = tk.BooleanVar()
            self.source_vars[source] = var
            ttk.Checkbutton(sources_frame, text=source.title(), 
                           variable=var).grid(row=i//2, column=i%2, sticky=tk.W, padx=(0, 20))
        
        scraping_frame.columnconfigure(1, weight=1)
        
    def load_settings(self):
        """Load current settings into the dialog"""
        # ChatGPT settings
        self.chatgpt_email.insert(0, self.app.settings_manager.get_setting('chatgpt', 'email', ''))
        self.chatgpt_password.insert(0, self.app.settings_manager.get_setting('chatgpt', 'password', ''))
        self.chatgpt_auto_login.set(self.app.settings_manager.get_setting('chatgpt', 'auto_login', False))
        
        # Facebook settings
        self.facebook_token.insert(0, self.app.settings_manager.get_setting('facebook', 'access_token', ''))
        self.facebook_page_id.insert(0, self.app.settings_manager.get_setting('facebook', 'page_id', ''))
        self.facebook_app_id.insert(0, self.app.settings_manager.get_setting('facebook', 'app_id', ''))
        self.facebook_app_secret.insert(0, self.app.settings_manager.get_setting('facebook', 'app_secret', ''))
        
        # Scraping settings
        self.refresh_interval.set(self.app.settings_manager.get_setting('scraping', 'refresh_interval', 30))
        self.max_topics.set(self.app.settings_manager.get_setting('scraping', 'max_topics', 10))
        
        sources = self.app.settings_manager.get_setting('scraping', 'sources', [])
        for source, var in self.source_vars.items():
            var.set(source in sources)
            
    def save_settings(self):
        """Save settings from the dialog"""
        try:
            # Get current settings
            current_settings = self.app.settings_manager.load_settings()
            
            # Update ChatGPT settings
            current_settings['chatgpt']['email'] = self.chatgpt_email.get()
            current_settings['chatgpt']['password'] = self.chatgpt_password.get()
            current_settings['chatgpt']['auto_login'] = self.chatgpt_auto_login.get()
            
            # Update Facebook settings
            current_settings['facebook']['access_token'] = self.facebook_token.get()
            current_settings['facebook']['page_id'] = self.facebook_page_id.get()
            current_settings['facebook']['app_id'] = self.facebook_app_id.get()
            current_settings['facebook']['app_secret'] = self.facebook_app_secret.get()
            
            # Update scraping settings
            current_settings['scraping']['refresh_interval'] = int(self.refresh_interval.get())
            current_settings['scraping']['max_topics'] = int(self.max_topics.get())
            
            sources = [source for source, var in self.source_vars.items() if var.get()]
            current_settings['scraping']['sources'] = sources
            
            # Save all settings
            self.app.settings_manager.save_settings(current_settings)
            
            messagebox.showinfo("Success", "Settings saved successfully!")
            self.dialog.destroy()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save settings: {e}")
            # Try individual setting saves as fallback
            try:
                self.app.settings_manager.set_setting('chatgpt', 'email', self.chatgpt_email.get())
                self.app.settings_manager.set_setting('chatgpt', 'password', self.chatgpt_password.get())
                self.app.settings_manager.set_setting('chatgpt', 'auto_login', self.chatgpt_auto_login.get())
                messagebox.showinfo("Partial Success", "ChatGPT settings saved. Some other settings may not have saved.")
                self.dialog.destroy()
            except Exception as e2:
                messagebox.showerror("Error", f"Failed to save any settings: {e2}")
            
    def test_chatgpt(self):
        """Test ChatGPT connection"""
        try:
            # Test opening ChatGPT
            self.app.chatgpt_automation.generate_post("Test topic: Latest technology news")
            messagebox.showinfo("Success", "ChatGPT opened successfully in your browser!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open ChatGPT: {e}")
        
    def test_facebook(self):
        """Test Facebook connection"""
        messagebox.showinfo("Test", "Facebook connection test will be implemented.")
