"""
Comprehensive error handling and logging system
"""

import logging
import traceback
import sys
import os
from datetime import datetime
from typing import Optional, Dict, Any
import json

class ErrorHandler:
    def __init__(self, log_file: str = "error_log.txt"):
        self.log_file = log_file
        self.setup_logging()
        
    def setup_logging(self):
        """Setup comprehensive logging configuration"""
        # Create logs directory if it doesn't exist
        os.makedirs("logs", exist_ok=True)
        
        # Configure root logger
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(f"logs/{self.log_file}", encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        
        # Create specific loggers for different components
        self.web_scraper_logger = logging.getLogger('web_scraper')
        self.chatgpt_logger = logging.getLogger('chatgpt_automation')
        self.facebook_logger = logging.getLogger('facebook_api')
        self.ui_logger = logging.getLogger('ui_components')
        self.settings_logger = logging.getLogger('settings_manager')
        
        # Set log levels
        for logger in [self.web_scraper_logger, self.chatgpt_logger, 
                      self.facebook_logger, self.ui_logger, self.settings_logger]:
            logger.setLevel(logging.INFO)
            
    def log_error(self, component: str, error: Exception, context: Optional[Dict[str, Any]] = None):
        """Log an error with context information"""
        error_info = {
            'timestamp': datetime.now().isoformat(),
            'component': component,
            'error_type': type(error).__name__,
            'error_message': str(error),
            'traceback': traceback.format_exc(),
            'context': context or {}
        }
        
        # Log to appropriate logger
        logger = getattr(self, f"{component}_logger", logging.getLogger(component))
        logger.error(f"Error in {component}: {error}")
        
        # Log detailed error info to file
        try:
            with open(f"logs/error_details.json", "a", encoding='utf-8') as f:
                f.write(json.dumps(error_info, indent=2) + "\n")
        except Exception as e:
            print(f"Failed to write error details: {e}")
            
    def handle_web_scraping_error(self, error: Exception, source: str, url: str = None):
        """Handle web scraping specific errors"""
        context = {
            'source': source,
            'url': url,
            'error_type': 'web_scraping'
        }
        self.log_error('web_scraper', error, context)
        
    def handle_chatgpt_error(self, error: Exception, action: str, step: str = None):
        """Handle ChatGPT automation specific errors"""
        context = {
            'action': action,
            'step': step,
            'error_type': 'chatgpt_automation'
        }
        self.log_error('chatgpt_automation', error, context)
        
    def handle_facebook_error(self, error: Exception, action: str, post_data: Dict = None):
        """Handle Facebook API specific errors"""
        context = {
            'action': action,
            'post_data': post_data,
            'error_type': 'facebook_api'
        }
        self.log_error('facebook_api', error, context)
        
    def handle_ui_error(self, error: Exception, component: str, user_action: str = None):
        """Handle UI specific errors"""
        context = {
            'component': component,
            'user_action': user_action,
            'error_type': 'ui_error'
        }
        self.log_error('ui_components', error, context)
        
    def handle_settings_error(self, error: Exception, operation: str, setting_key: str = None):
        """Handle settings specific errors"""
        context = {
            'operation': operation,
            'setting_key': setting_key,
            'error_type': 'settings_error'
        }
        self.log_error('settings_manager', error, context)
        
    def get_error_summary(self) -> Dict[str, Any]:
        """Get a summary of recent errors"""
        try:
            error_file = "logs/error_details.json"
            if not os.path.exists(error_file):
                return {'total_errors': 0, 'recent_errors': []}
                
            with open(error_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            recent_errors = []
            total_errors = len(lines)
            
            # Get last 10 errors
            for line in lines[-10:]:
                try:
                    error_data = json.loads(line.strip())
                    recent_errors.append({
                        'timestamp': error_data.get('timestamp'),
                        'component': error_data.get('component'),
                        'error_type': error_data.get('error_type'),
                        'error_message': error_data.get('error_message')
                    })
                except json.JSONDecodeError:
                    continue
                    
            return {
                'total_errors': total_errors,
                'recent_errors': recent_errors
            }
            
        except Exception as e:
            return {'total_errors': 0, 'recent_errors': [], 'error': str(e)}
            
    def clear_error_logs(self):
        """Clear error logs"""
        try:
            error_file = "logs/error_details.json"
            if os.path.exists(error_file):
                os.remove(error_file)
                
            # Clear main log file
            log_file = f"logs/{self.log_file}"
            if os.path.exists(log_file):
                with open(log_file, 'w', encoding='utf-8') as f:
                    f.write("")
                    
        except Exception as e:
            print(f"Failed to clear error logs: {e}")


class SafeExecutor:
    """Context manager for safe execution with error handling"""
    
    def __init__(self, error_handler: ErrorHandler, component: str, action: str = None):
        self.error_handler = error_handler
        self.component = component
        self.action = action
        
    def __enter__(self):
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            context = {'action': self.action} if self.action else {}
            self.error_handler.log_error(self.component, exc_val, context)
            return True  # Suppress the exception
        return False


def safe_execute(error_handler: ErrorHandler, component: str, action: str = None):
    """Decorator for safe execution with error handling"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                context = {'action': action, 'function': func.__name__}
                error_handler.log_error(component, e, context)
                return None
        return wrapper
    return decorator
