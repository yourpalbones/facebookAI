"""
Facebook Graph API integration for posting content
"""

import requests
import json
import logging
from typing import Optional, Dict, Any
import os
from urllib.parse import urlencode

class FacebookAPI:
    def __init__(self):
        self.access_token = None
        self.page_id = None
        self.base_url = "https://graph.facebook.com/v18.0"
        self.logger = logging.getLogger(__name__)
        
    def set_credentials(self, access_token: str, page_id: str):
        """Set Facebook API credentials"""
        self.access_token = access_token
        self.page_id = page_id
        self.logger.info("Facebook API credentials set")
        
    def get_auth_url(self) -> str:
        """Generate Facebook OAuth URL for getting access token"""
        app_id = "your_app_id"  # Replace with your Facebook App ID
        
        params = {
            'client_id': app_id,
            'redirect_uri': 'https://localhost:8080/callback',  # You'll need to set this up
            'scope': 'pages_manage_posts,pages_read_engagement',
            'response_type': 'code'
        }
        
        auth_url = f"https://www.facebook.com/v18.0/dialog/oauth?{urlencode(params)}"
        return auth_url
        
    def exchange_code_for_token(self, code: str) -> Optional[str]:
        """Exchange authorization code for access token"""
        try:
            app_id = "your_app_id"  # Replace with your Facebook App ID
            app_secret = "your_app_secret"  # Replace with your Facebook App Secret
            
            params = {
                'client_id': app_id,
                'client_secret': app_secret,
                'redirect_uri': 'https://localhost:8080/callback',
                'code': code
            }
            
            response = requests.get(
                f"{self.base_url}/oauth/access_token",
                params=params
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get('access_token')
            else:
                self.logger.error(f"Error exchanging code for token: {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Error exchanging code for token: {e}")
            return None
            
    def get_page_access_token(self, user_access_token: str) -> Optional[str]:
        """Get page access token for posting"""
        try:
            response = requests.get(
                f"{self.base_url}/me/accounts",
                params={'access_token': user_access_token}
            )
            
            if response.status_code == 200:
                data = response.json()
                pages = data.get('data', [])
                
                if pages:
                    # Use the first page or find by page_id
                    page = pages[0]
                    if self.page_id:
                        for p in pages:
                            if p['id'] == self.page_id:
                                page = p
                                break
                                
                    return page.get('access_token')
                else:
                    self.logger.error("No pages found for this user")
                    return None
            else:
                self.logger.error(f"Error getting pages: {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Error getting page access token: {e}")
            return None
            
    def post_content(self, content: str, image_path: Optional[str] = None) -> bool:
        """Post content to Facebook page"""
        try:
            if not self.access_token or not self.page_id:
                self.logger.error("Facebook credentials not set")
                return False
                
            if image_path and os.path.exists(image_path):
                return self.post_with_image(content, image_path)
            else:
                return self.post_text_only(content)
                
        except Exception as e:
            self.logger.error(f"Error posting to Facebook: {e}")
            return False
            
    def post_text_only(self, content: str) -> bool:
        """Post text-only content to Facebook"""
        try:
            url = f"{self.base_url}/{self.page_id}/feed"
            
            params = {
                'message': content,
                'access_token': self.access_token
            }
            
            response = requests.post(url, data=params)
            
            if response.status_code == 200:
                self.logger.info("Successfully posted text content to Facebook")
                return True
            else:
                self.logger.error(f"Error posting text content: {response.text}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error posting text content: {e}")
            return False
            
    def post_with_image(self, content: str, image_path: str) -> bool:
        """Post content with image to Facebook"""
        try:
            # First, upload the image
            image_id = self.upload_image(image_path)
            if not image_id:
                return False
                
            # Then post with the image
            url = f"{self.base_url}/{self.page_id}/feed"
            
            params = {
                'message': content,
                'object_attachment': image_id,
                'access_token': self.access_token
            }
            
            response = requests.post(url, data=params)
            
            if response.status_code == 200:
                self.logger.info("Successfully posted content with image to Facebook")
                return True
            else:
                self.logger.error(f"Error posting content with image: {response.text}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error posting content with image: {e}")
            return False
            
    def upload_image(self, image_path: str) -> Optional[str]:
        """Upload image to Facebook and return photo ID"""
        try:
            url = f"{self.base_url}/{self.page_id}/photos"
            
            with open(image_path, 'rb') as image_file:
                files = {'source': image_file}
                params = {
                    'access_token': self.access_token,
                    'published': 'false'  # Don't publish immediately
                }
                
                response = requests.post(url, files=files, data=params)
                
                if response.status_code == 200:
                    data = response.json()
                    photo_id = data.get('id')
                    self.logger.info(f"Successfully uploaded image: {photo_id}")
                    return photo_id
                else:
                    self.logger.error(f"Error uploading image: {response.text}")
                    return None
                    
        except Exception as e:
            self.logger.error(f"Error uploading image: {e}")
            return None
            
    def get_page_info(self) -> Optional[Dict[str, Any]]:
        """Get information about the Facebook page"""
        try:
            if not self.access_token or not self.page_id:
                return None
                
            url = f"{self.base_url}/{self.page_id}"
            params = {
                'fields': 'name,id,category',
                'access_token': self.access_token
            }
            
            response = requests.get(url, params=params)
            
            if response.status_code == 200:
                return response.json()
            else:
                self.logger.error(f"Error getting page info: {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Error getting page info: {e}")
            return None
            
    def test_connection(self) -> bool:
        """Test Facebook API connection"""
        try:
            if not self.access_token or not self.page_id:
                return False
                
            page_info = self.get_page_info()
            if page_info:
                self.logger.info(f"Facebook API connection successful. Page: {page_info.get('name')}")
                return True
            else:
                return False
                
        except Exception as e:
            self.logger.error(f"Error testing Facebook connection: {e}")
            return False
