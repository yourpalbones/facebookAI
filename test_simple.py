#!/usr/bin/env python3
"""
Simple test script for the browser-based ChatGPT integration
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.simple_chatgpt import SimpleChatGPT

def test_simple_chatgpt():
    """Test the simple ChatGPT integration"""
    print("Testing Simple ChatGPT Integration...")
    print("=" * 50)
    
    # Create ChatGPT instance
    chatgpt = SimpleChatGPT()
    
    # Test topic
    test_topic = "Breaking: Major tech company announces new AI breakthrough"
    
    print(f"Test topic: {test_topic}")
    print("\nThis will open ChatGPT in your browser with the topic pre-filled.")
    print("Make sure you're already logged into ChatGPT in your browser.")
    
    input("\nPress Enter to continue...")
    
    try:
        print("\nOpening ChatGPT...")
        chatgpt.generate_post(test_topic)
        print("✅ ChatGPT opened successfully!")
        print("\nInstructions:")
        print("1. ChatGPT should open in your browser")
        print("2. The prompt should be pre-filled")
        print("3. Wait for ChatGPT to generate the post")
        print("4. Copy the generated post")
        print("5. Paste it back into the application")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
        
    print("\n🎉 Simple ChatGPT integration is working!")
    return True

if __name__ == "__main__":
    success = test_simple_chatgpt()
    if success:
        print("\n✅ The simple approach works! No more ChromeDriver issues.")
    else:
        print("\n❌ There was an issue with the simple approach.")
