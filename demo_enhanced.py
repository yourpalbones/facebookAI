#!/usr/bin/env python3
"""
Demo of the enhanced social media content manager
"""

import webbrowser
import urllib.parse

def demo_enhanced_features():
    """Demonstrate the enhanced features"""
    print("Enhanced Social Media Content Manager Demo")
    print("=" * 50)
    
    # Example topic
    topic = "Breaking: Major tech company announces new AI breakthrough"
    
    # Create the enhanced prompt
    prompt = f"""Create engaging social media content about: {topic}

Please provide:

1. FACEBOOK POST (optimized for Facebook):
- Write in a conversational, engaging tone
- 1-3 sentences, up to 200 characters
- Include 2-3 relevant hashtags
- Make it shareable and interesting
- Focus on the most compelling aspect
- Use emojis if appropriate

2. TWITTER POST (optimized for Twitter):
- Conversational tone
- Under 280 characters
- Include 1-2 relevant hashtags
- Make it engaging and shareable
- Can be slightly different from Facebook version

3. GENERATE A REALISTIC CARTOON IMAGE:
- Create a realistic cartoon-style image that would accompany this post
- Focus on the main subject/theme
- Keep it family-friendly and engaging
- Make it colorful and eye-catching for social media

Format your response exactly like this:

FACEBOOK:
[Your Facebook post here]

TWITTER:
[Your Twitter post here]

IMAGE:
[Generate a realistic cartoon image of...]

After providing the text content, please generate the image using your image generation capabilities."""
    
    print(f"Topic: {topic}")
    print("\nEnhanced Features:")
    print("✅ Facebook posts: Hook-first, conversational, engagement prompts")
    print("✅ Twitter posts: Punchy, witty, strong hooks, minimal hashtags")
    print("✅ Realistic cartoon/meme image generation directly in ChatGPT")
    print("✅ Separate posting to Facebook and Twitter")
    print("✅ Quality guidelines: Community hangout vs Punchline machine")
    
    # URL encode the prompt
    encoded_prompt = urllib.parse.quote(prompt)
    chatgpt_url = f"https://chat.openai.com/?q={encoded_prompt}"
    
    print(f"\nChatGPT URL: {chatgpt_url}")
    
    # Ask if user wants to test
    response = input("\nDo you want to open ChatGPT with the enhanced prompt? (y/n): ")
    if response.lower() == 'y':
        print("Opening ChatGPT...")
        webbrowser.open(chatgpt_url)
        print("\nChatGPT opened! The response will include:")
        print("- FACEBOOK: Hook-first, conversational post with engagement prompt")
        print("- TWITTER: Punchy, witty post with strong hook and minimal hashtags")
        print("- IMAGE: ChatGPT will generate a realistic cartoon/meme-style image")
        print("\nCopy the text content and download the generated image, then add both to the application.")
    else:
        print("Demo completed without opening browser.")
    
    print("\n🎉 Enhanced features demo completed!")
    print("\nNew Workflow:")
    print("1. Select from 100 trending topics")
    print("2. Click 'Create Post' - ChatGPT opens with quality-focused prompt")
    print("3. ChatGPT generates:")
    print("   - Facebook: Hook-first, conversational post with engagement prompt")
    print("   - Twitter: Punchy, witty post with strong hook")
    print("   - Image: Realistic cartoon/meme-style visual")
    print("4. Copy the text content and download the generated image")
    print("5. Paste text into application - content is automatically parsed")
    print("6. Add the downloaded image using 'Select Image'")
    print("7. Click 'Post to Facebook' or 'Post to Twitter' to post manually")
    print("8. High-quality, engaging content ready for social media!")

if __name__ == "__main__":
    demo_enhanced_features()
