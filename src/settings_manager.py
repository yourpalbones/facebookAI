"""
Settings and credentials management
"""

import json
import os
import logging
from typing import Dict, Any, Optional
from cryptography.fernet import Fernet
import base64

class SettingsManager:
    def __init__(self):
        self.settings_file = "settings.json"
        self.encrypted_file = "credentials.enc"
        self.key_file = "key.key"
        self.logger = logging.getLogger(__name__)
        self.cipher_suite = None
        
        # Initialize encryption
        self.setup_encryption()
        
        # Default settings
        self.default_settings = {
            "chatgpt": {
                "email": "",
                "password": "",
                "auto_login": False
            },
            "facebook": {
                "access_token": "",
                "page_id": "",
                "app_id": "",
                "app_secret": ""
            },
            "scraping": {
                "refresh_interval": 30,  # minutes
                "max_topics": 10,
                "sources": [
                    "reddit",
                    "espn", 
                    "imdb",
                    "gaming",
                    "entertainment",
                    "google_trends"
                ]
            },
            "ui": {
                "theme": "light",
                "window_size": "1200x800",
                "auto_refresh": True
            }
        }
        
    def setup_encryption(self):
        """Setup encryption for sensitive data"""
        try:
            if os.path.exists(self.key_file):
                with open(self.key_file, 'rb') as f:
                    key = f.read()
            else:
                key = Fernet.generate_key()
                with open(self.key_file, 'wb') as f:
                    f.write(key)
                    
            self.cipher_suite = Fernet(key)
            self.logger.info("Encryption setup completed")
            
        except Exception as e:
            self.logger.error(f"Error setting up encryption: {e}")
            self.cipher_suite = None
            
    def encrypt_data(self, data: str) -> str:
        """Encrypt sensitive data"""
        try:
            if self.cipher_suite:
                encrypted_data = self.cipher_suite.encrypt(data.encode())
                return base64.b64encode(encrypted_data).decode()
            else:
                return data  # Fallback to unencrypted
        except Exception as e:
            self.logger.error(f"Error encrypting data: {e}")
            return data
            
    def decrypt_data(self, encrypted_data: str) -> str:
        """Decrypt sensitive data"""
        try:
            if self.cipher_suite:
                decoded_data = base64.b64decode(encrypted_data.encode())
                decrypted_data = self.cipher_suite.decrypt(decoded_data)
                return decrypted_data.decode()
            else:
                return encrypted_data  # Fallback to unencrypted
        except Exception as e:
            self.logger.error(f"Error decrypting data: {e}")
            return encrypted_data
            
    def load_settings(self) -> Dict[str, Any]:
        """Load settings from file"""
        try:
            settings = self.default_settings.copy()
            
            # Load regular settings
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    file_settings = json.load(f)
                    settings.update(file_settings)
                    
            # Load encrypted credentials
            encrypted_credentials = self.load_encrypted_credentials()
            if encrypted_credentials:
                settings.update(encrypted_credentials)
                
            # Merge with defaults for any missing keys
            merged_settings = self.merge_with_defaults(settings)
            self.logger.info("Settings loaded successfully")
            return merged_settings
                
        except Exception as e:
            self.logger.error(f"Error loading settings: {e}")
            return self.default_settings.copy()
            
    def save_settings(self, settings: Dict[str, Any]):
        """Save settings to file"""
        try:
            # Separate sensitive data
            sensitive_data = {}
            safe_settings = {}
            
            for category, data in settings.items():
                if category in ['chatgpt', 'facebook']:
                    sensitive_data[category] = data
                else:
                    safe_settings[category] = data
                    
            # Save non-sensitive settings
            with open(self.settings_file, 'w') as f:
                json.dump(safe_settings, f, indent=2)
                
            # Save encrypted sensitive data
            if sensitive_data:
                self.save_encrypted_credentials(sensitive_data)
                
            self.logger.info("Settings saved successfully")
            
        except Exception as e:
            self.logger.error(f"Error saving settings: {e}")
            # Fallback: save everything to regular settings file
            try:
                with open(self.settings_file, 'w') as f:
                    json.dump(settings, f, indent=2)
                self.logger.info("Settings saved to fallback file")
            except Exception as e2:
                self.logger.error(f"Fallback save also failed: {e2}")
            
    def save_encrypted_credentials(self, credentials: Dict[str, Any]):
        """Save encrypted credentials"""
        try:
            # Encrypt sensitive fields
            encrypted_credentials = {}
            for category, data in credentials.items():
                encrypted_credentials[category] = {}
                for key, value in data.items():
                    if value:  # Only encrypt non-empty values
                        encrypted_credentials[category][key] = self.encrypt_data(str(value))
                    else:
                        encrypted_credentials[category][key] = ""
                        
            with open(self.encrypted_file, 'w') as f:
                json.dump(encrypted_credentials, f, indent=2)
                
        except Exception as e:
            self.logger.error(f"Error saving encrypted credentials: {e}")
            
    def load_encrypted_credentials(self) -> Dict[str, Any]:
        """Load and decrypt credentials"""
        try:
            if os.path.exists(self.encrypted_file):
                with open(self.encrypted_file, 'r') as f:
                    encrypted_credentials = json.load(f)
                    
                # Decrypt sensitive fields
                decrypted_credentials = {}
                for category, data in encrypted_credentials.items():
                    decrypted_credentials[category] = {}
                    for key, value in data.items():
                        if value:  # Only decrypt non-empty values
                            decrypted_credentials[category][key] = self.decrypt_data(value)
                        else:
                            decrypted_credentials[category][key] = ""
                            
                return decrypted_credentials
            else:
                return {}
                
        except Exception as e:
            self.logger.error(f"Error loading encrypted credentials: {e}")
            return {}
            
    def get_setting(self, category: str, key: str, default: Any = None) -> Any:
        """Get a specific setting value"""
        try:
            settings = self.load_settings()
            credentials = self.load_encrypted_credentials()
            
            # Check in credentials first (for sensitive data)
            if category in credentials and key in credentials[category]:
                return credentials[category][key]
                
            # Check in regular settings
            if category in settings and key in settings[category]:
                return settings[category][key]
                
            # Check in defaults
            if category in self.default_settings and key in self.default_settings[category]:
                return self.default_settings[category][key]
                
            return default
            
        except Exception as e:
            self.logger.error(f"Error getting setting {category}.{key}: {e}")
            return default
            
    def set_setting(self, category: str, key: str, value: Any):
        """Set a specific setting value"""
        try:
            settings = self.load_settings()
            credentials = self.load_encrypted_credentials()
            
            # Determine if this is sensitive data
            if category in ['chatgpt', 'facebook']:
                if category not in credentials:
                    credentials[category] = {}
                credentials[category][key] = value
                self.save_encrypted_credentials(credentials)
            else:
                if category not in settings:
                    settings[category] = {}
                settings[category][key] = value
                self.save_settings(settings)
                
            self.logger.info(f"Setting {category}.{key} updated")
            
        except Exception as e:
            self.logger.error(f"Error setting {category}.{key}: {e}")
            
    def merge_with_defaults(self, settings: Dict[str, Any]) -> Dict[str, Any]:
        """Merge loaded settings with defaults"""
        merged = self.default_settings.copy()
        
        for category, data in settings.items():
            if category in merged:
                merged[category].update(data)
            else:
                merged[category] = data
                
        return merged
        
    def reset_settings(self):
        """Reset all settings to defaults"""
        try:
            if os.path.exists(self.settings_file):
                os.remove(self.settings_file)
            if os.path.exists(self.encrypted_file):
                os.remove(self.encrypted_file)
                
            self.logger.info("Settings reset to defaults")
            
        except Exception as e:
            self.logger.error(f"Error resetting settings: {e}")
            
    def export_settings(self, filepath: str):
        """Export settings to a file"""
        try:
            settings = self.load_settings()
            credentials = self.load_encrypted_credentials()
            
            # Merge all settings
            all_settings = {**settings, **credentials}
            
            with open(filepath, 'w') as f:
                json.dump(all_settings, f, indent=2)
                
            self.logger.info(f"Settings exported to {filepath}")
            
        except Exception as e:
            self.logger.error(f"Error exporting settings: {e}")
            
    def import_settings(self, filepath: str):
        """Import settings from a file"""
        try:
            with open(filepath, 'r') as f:
                imported_settings = json.load(f)
                
            self.save_settings(imported_settings)
            self.logger.info(f"Settings imported from {filepath}")
            
        except Exception as e:
            self.logger.error(f"Error importing settings: {e}")
