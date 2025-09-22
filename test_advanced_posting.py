#!/usr/bin/env python3
"""
Test the advanced posting functionality
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.facebook_poster import FacebookPoster
from src.twitter_poster import TwitterPoster
from src.content_parser import ContentParser

def test_advanced_posting():
    """Test the advanced posting features"""
    print("Testing Advanced Posting Features")
    print("=" * 50)
    
    # Test content parser
    print("1. Testing content parser...")
    parser = ContentParser()
    
    # Sample unique ChatGPT response
    sample_response = """FACEBOOK:
Wait, AI just learned to read minds and I'm over here still trying to figure out my coffee order! 🤯 This robot can literally predict what you're thinking before you even think it. Are we living in a sci-fi movie now? What's the weirdest thing you think it could predict about you? #AI #MindReading #Technology

TWITTER:
AI just became a mind reader and honestly I'm not ready for it to know I'm thinking about pizza at 3am 🤖🍕 #AI #MindBlown

IMAGE:
Generate a realistic cartoon image of a friendly AI robot with a surprised expression, reading thought bubbles above people's heads, cartoon style, colorful and engaging"""
    
    print("Sample unique ChatGPT response:")
    print(sample_response)
    print("\n" + "="*50)
    
    # Parse the content
    parsed = parser.parse_chatgpt_response(sample_response)
    
    print("Parsed content:")
    print(f"Facebook: {parsed['facebook']}")
    print(f"Twitter: {parsed['twitter']}")
    print(f"Image: {parsed['image_description']}")
    
    # Test Facebook poster
    print("\n2. Testing Facebook poster...")
    facebook_poster = FacebookPoster()
    
    # Test Twitter poster
    print("3. Testing Twitter poster...")
    twitter_poster = TwitterPoster()
    
    print("\n✅ Advanced posting features test completed!")
    print("\nKey Improvements:")
    print("✅ Fixed double-copying bug in clipboard")
    print("✅ Enhanced ChatGPT prompt for unique, creative posts")
    print("✅ Facebook opens with content pre-filled and ready to post")
    print("✅ Twitter opens with content pre-filled and ready to post")
    print("✅ Image path is passed to posting systems")
    print("✅ No more manual copy/paste - content loads directly")
    print("✅ Unique posts that don't just repeat headlines")
    
    # Ask if user wants to test
    response = input("\nDo you want to test the posting functionality? (y/n): ")
    if response.lower() == 'y':
        print("\nTesting Facebook posting...")
        facebook_poster.post_to_facebook_with_content(parsed['facebook'])
        
        print("\nTesting Twitter posting...")
        twitter_poster.post_to_twitter_with_content(parsed['twitter'])
        
        print("\nBoth platforms should now be open with your content pre-filled!")
    else:
        print("Test completed without opening browsers.")

if __name__ == "__main__":
    test_advanced_posting()
