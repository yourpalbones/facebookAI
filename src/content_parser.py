"""
Content parser for extracting Facebook, Twitter, and Image content from ChatGPT responses
"""

import re
import logging
from typing import Dict, Optional

class ContentParser:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def parse_chatgpt_response(self, response: str) -> Dict[str, str]:
        """Parse ChatGPT response to extract Facebook, Twitter, and Image content"""
        try:
            # Clean up the response
            response = response.strip()
            
            # Initialize result dictionary
            result = {
                'facebook': '',
                'twitter': '',
                'image_description': '',
                'raw_response': response
            }
            
            # Try to extract Facebook content
            facebook_match = re.search(r'FACEBOOK:\s*(.*?)(?=TWITTER:|IMAGE:|$)', response, re.DOTALL | re.IGNORECASE)
            if facebook_match:
                result['facebook'] = facebook_match.group(1).strip()
            
            # Try to extract Twitter content
            twitter_match = re.search(r'TWITTER:\s*(.*?)(?=IMAGE:|FACEBOOK:|$)', response, re.DOTALL | re.IGNORECASE)
            if twitter_match:
                result['twitter'] = twitter_match.group(1).strip()
            
            # Try to extract Image description
            image_match = re.search(r'IMAGE:\s*(.*?)(?=FACEBOOK:|TWITTER:|$)', response, re.DOTALL | re.IGNORECASE)
            if image_match:
                result['image_description'] = image_match.group(1).strip()
            
            # If no structured format found, try to extract from plain text
            if not any([result['facebook'], result['twitter'], result['image_description']]):
                self.logger.info("No structured format found, attempting to parse plain text")
                result = self.parse_plain_text(response)
            
            # Clean up extracted content
            for key in ['facebook', 'twitter', 'image_description']:
                result[key] = self.clean_content(result[key])
            
            self.logger.info(f"Parsed content - Facebook: {len(result['facebook'])} chars, Twitter: {len(result['twitter'])} chars, Image: {len(result['image_description'])} chars")
            
            return result
            
        except Exception as e:
            self.logger.error(f"Error parsing ChatGPT response: {e}")
            return {
                'facebook': response,
                'twitter': response,
                'image_description': '',
                'raw_response': response
            }
    
    def parse_plain_text(self, text: str) -> Dict[str, str]:
        """Parse plain text response when structured format is not found"""
        result = {
            'facebook': text,
            'twitter': text,
            'image_description': '',
            'raw_response': text
        }
        
        # Try to find the best content for each platform
        lines = text.split('\n')
        
        # Look for the longest line as Facebook post
        longest_line = max(lines, key=len) if lines else text
        result['facebook'] = longest_line
        
        # Look for shorter content for Twitter
        short_lines = [line for line in lines if len(line) <= 280 and len(line) > 10]
        if short_lines:
            result['twitter'] = short_lines[0]
        else:
            # Truncate the longest line for Twitter
            result['twitter'] = longest_line[:277] + "..." if len(longest_line) > 280 else longest_line
        
        return result
    
    def clean_content(self, content: str) -> str:
        """Clean up content by removing extra whitespace and formatting"""
        if not content:
            return ""
        
        # Remove extra whitespace
        content = re.sub(r'\s+', ' ', content)
        
        # Remove common prefixes/suffixes
        content = re.sub(r'^(FACEBOOK|TWITTER|IMAGE):\s*', '', content, flags=re.IGNORECASE)
        
        # Remove quotes if the entire content is quoted
        if content.startswith('"') and content.endswith('"'):
            content = content[1:-1]
        
        return content.strip()
    
    def validate_content(self, content: Dict[str, str]) -> Dict[str, bool]:
        """Validate that content meets platform requirements"""
        validation = {
            'facebook_valid': False,
            'twitter_valid': False,
            'image_valid': False
        }
        
        # Validate Facebook content
        if content['facebook'] and len(content['facebook']) <= 200:
            validation['facebook_valid'] = True
        
        # Validate Twitter content
        if content['twitter'] and len(content['twitter']) <= 280:
            validation['twitter_valid'] = True
        
        # Validate Image description
        if content['image_description'] and len(content['image_description']) > 10:
            validation['image_valid'] = True
        
        return validation
