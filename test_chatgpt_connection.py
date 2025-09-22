#!/usr/bin/env python3
"""
Test script to debug ChatGPT connection issues
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.chatgpt_automation import ChatGPTAutomation
import time

def test_chatgpt_connection():
    """Test ChatGPT connection with detailed logging"""
    print("Testing ChatGPT Connection...")
    print("=" * 50)
    
    # Get credentials from user
    email = input("Enter your Gmail address: ").strip()
    if not email:
        print("No email provided. Exiting.")
        return False
        
    password = input("Enter your Gmail password: ").strip()
    if not password:
        print("No password provided. Exiting.")
        return False
    
    print(f"\nTesting connection with: {email}")
    print("This will open Chrome browser and attempt to log into ChatGPT...")
    print("Watch the browser window to see what happens.")
    
    input("\nPress Enter to continue...")
    
    # Create ChatGPT automation instance
    chatgpt = ChatGPTAutomation()
    
    try:
        print("\n1. Setting up Chrome WebDriver...")
        if not chatgpt.setup_driver():
            print("❌ Failed to setup Chrome WebDriver")
            return False
        print("✅ Chrome WebDriver setup successful")
        
        print("\n2. Attempting to login to ChatGPT...")
        print("   - This may take 30-60 seconds")
        print("   - Watch the browser window for popup windows")
        print("   - The browser will handle Gmail login automatically")
        
        success = chatgpt.login(email, password)
        
        if success:
            print("✅ ChatGPT login successful!")
            print("\n3. Testing post generation...")
            
            # Test generating a simple post
            test_topic = "Test topic: Latest technology news"
            post = chatgpt.generate_post(test_topic)
            
            if post:
                print("✅ Post generation successful!")
                print(f"Generated post: {post[:100]}...")
            else:
                print("❌ Post generation failed")
                
        else:
            print("❌ ChatGPT login failed")
            print("\nTroubleshooting tips:")
            print("- Check if your Gmail credentials are correct")
            print("- Make sure you can manually log into ChatGPT with Gmail")
            print("- Check if 2FA is enabled (may need app-specific password)")
            print("- Look at the browser window to see what happened")
            
    except Exception as e:
        print(f"❌ Error during test: {e}")
        
    finally:
        print("\n4. Cleaning up...")
        try:
            chatgpt.close()
            print("✅ Browser closed successfully")
        except:
            print("⚠️  Browser cleanup had issues")
            
    print("\n" + "=" * 50)
    print("Test completed!")
    return success

if __name__ == "__main__":
    success = test_chatgpt_connection()
    if success:
        print("\n🎉 ChatGPT connection is working!")
    else:
        print("\n❌ ChatGPT connection needs troubleshooting")
        print("Check the troubleshooting guide for more help.")
