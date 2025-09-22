#!/usr/bin/env python3
"""
Test the Facebook posting fix
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.facebook_poster import FacebookPoster

def test_facebook_posting():
    """Test Facebook posting with multiple methods"""
    print("Testing Facebook Posting Fix")
    print("=" * 40)
    
    # Test content
    test_content = "Test post: AI just learned to read minds! 🤯 What's the weirdest thing you think it could predict about you? #AI #MindReading"
    
    print(f"Test content: {test_content}")
    print("\nTesting Facebook posting methods...")
    
    # Create Facebook poster
    facebook_poster = FacebookPoster()
    
    # Test the posting
    print("\nOpening Facebook with test content...")
    success = facebook_poster.post_to_facebook_with_content(test_content)
    
    if success:
        print("✅ Facebook posting test completed!")
        print("\nWhat should happen:")
        print("1. Facebook should open in your browser")
        print("2. Your content should be copied to clipboard")
        print("3. Instructions should appear")
        print("4. You can paste (Ctrl+V) your content into Facebook")
    else:
        print("❌ Facebook posting test failed")
    
    print("\nIf Facebook shows 'feed unavailable', try:")
    print("- Log into Facebook first")
    print("- Use the clipboard content (Ctrl+V)")
    print("- Try the 'What's on your mind?' box")

if __name__ == "__main__":
    test_facebook_posting()
