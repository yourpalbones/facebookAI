#!/usr/bin/env python3
"""
Test script to verify settings are saving and loading correctly
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.settings_manager import SettingsManager

def test_settings():
    """Test settings save and load functionality"""
    print("Testing Settings Manager...")
    
    # Create settings manager
    sm = SettingsManager()
    
    # Test data
    test_settings = {
        'chatgpt': {
            'email': 'test@gmail.com',
            'password': 'testpassword123',
            'auto_login': True
        },
        'facebook': {
            'access_token': 'test_token',
            'page_id': 'test_page_id',
            'app_id': 'test_app_id',
            'app_secret': 'test_app_secret'
        },
        'scraping': {
            'refresh_interval': 30,
            'max_topics': 50,
            'sources': ['reddit', 'espn', 'imdb']
        }
    }
    
    print("1. Testing settings save...")
    try:
        sm.save_settings(test_settings)
        print("✓ Settings saved successfully")
    except Exception as e:
        print(f"✗ Error saving settings: {e}")
        return False
    
    print("2. Testing settings load...")
    try:
        loaded_settings = sm.load_settings()
        print("✓ Settings loaded successfully")
        
        # Check if ChatGPT settings are loaded
        if 'chatgpt' in loaded_settings:
            chatgpt_settings = loaded_settings['chatgpt']
            if chatgpt_settings.get('email') == 'test@gmail.com':
                print("✓ ChatGPT email loaded correctly")
            else:
                print(f"✗ ChatGPT email mismatch: {chatgpt_settings.get('email')}")
                return False
                
            if chatgpt_settings.get('password') == 'testpassword123':
                print("✓ ChatGPT password loaded correctly")
            else:
                print(f"✗ ChatGPT password mismatch: {chatgpt_settings.get('password')}")
                return False
        else:
            print("✗ ChatGPT settings not found in loaded settings")
            return False
            
    except Exception as e:
        print(f"✗ Error loading settings: {e}")
        return False
    
    print("3. Testing individual setting get/set...")
    try:
        # Test individual setting
        sm.set_setting('chatgpt', 'email', 'newemail@gmail.com')
        email = sm.get_setting('chatgpt', 'email')
        if email == 'newemail@gmail.com':
            print("✓ Individual setting get/set works")
        else:
            print(f"✗ Individual setting mismatch: {email}")
            return False
            
    except Exception as e:
        print(f"✗ Error with individual settings: {e}")
        return False
    
    print("\n🎉 All tests passed! Settings are working correctly.")
    return True

if __name__ == "__main__":
    success = test_settings()
    if not success:
        print("\n❌ Some tests failed. Check the output above.")
        sys.exit(1)
    else:
        print("\n✅ Settings system is working properly!")
