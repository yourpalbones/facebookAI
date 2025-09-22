#!/usr/bin/env python3
"""
Demo of the simple ChatGPT approach
"""

import webbrowser
import urllib.parse

def demo_simple_chatgpt():
    """Demonstrate the simple ChatGPT approach"""
    print("Simple ChatGPT Integration Demo")
    print("=" * 40)
    
    # Example topic
    topic = "Breaking: Major tech company announces new AI breakthrough"
    
    # Create the prompt
    prompt = f"""Create an engaging social media post about: {topic}

Requirements:
- Write in a conversational, engaging tone
- Keep it under 280 characters for Twitter compatibility
- Include relevant hashtags (2-3 max)
- Make it shareable and interesting
- Don't include any promotional language
- Focus on the most interesting aspect of the topic

Format the response as just the post content, no additional commentary."""
    
    # URL encode the prompt
    encoded_prompt = urllib.parse.quote(prompt)
    
    # Create ChatGPT URL
    chatgpt_url = f"https://chat.openai.com/?q={encoded_prompt}"
    
    print(f"Topic: {topic}")
    print(f"\nChatGPT URL: {chatgpt_url}")
    print("\nThis would open ChatGPT in your browser with the prompt pre-filled.")
    print("You would then copy the generated post and paste it back into the app.")
    
    # Ask if user wants to open it
    response = input("\nDo you want to open ChatGPT with this prompt? (y/n): ")
    if response.lower() == 'y':
        print("Opening ChatGPT...")
        webbrowser.open(chatgpt_url)
        print("ChatGPT opened! Copy the generated post and paste it back here.")
    else:
        print("Demo completed without opening browser.")

if __name__ == "__main__":
    demo_simple_chatgpt()
