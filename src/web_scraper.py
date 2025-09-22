"""
Enhanced Web Scraper for trending topics with time-based filtering and smart content filtering
"""

import requests
from bs4 import BeautifulSoup
import feedparser
import time
import random
from urllib.parse import urljoin, urlparse
import logging
from typing import List, Dict, Optional
import re
from datetime import datetime, timedelta
import json

class WebScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        self.logger = logging.getLogger(__name__)
        
        # Content filtering patterns
        self.exclude_patterns = [
            r'power ranking', r'weekly thread', r'daily thread', r'game thread',
            r'discussion thread', r'meta', r'moderator', r'admin',
            r'poll', r'survey', r'question', r'ask', r'what do you think',
            r'reminder', r'announcement', r'rule', r'guideline',
            r'free talk', r'off topic', r'general discussion'
        ]
        
        # Quality indicators
        self.quality_keywords = [
            r'breaking', r'news', r'trade', r'signing', r'injury', r'drama',
            r'scandal', r'controversy', r'launch', r'release', r'update',
            r'win', r'upset', r'comeback', r'victory', r'defeat'
        ]
        
    def scrape_all_sources(self) -> List[Dict]:
        """Scrape trending topics from all configured sources with time-based prioritization"""
        all_topics = []
        
        # Time-based scraping strategy
        time_windows = [
            (4, "last 4 hours"),    # Priority 1: Last 4 hours
            (12, "last 12 hours"),  # Priority 2: Last 12 hours  
            (24, "last 24 hours"),  # Priority 3: Last 24 hours
            (48, "last 48 hours")   # Priority 4: Last 48 hours
        ]
        
        for hours, description in time_windows:
            self.logger.info(f"Scraping content from {description}")
            
            # Reddit sources with time filtering
            reddit_sources = [
                f'https://www.reddit.com/r/sports/hot.json?t=hour&limit=25',
                f'https://www.reddit.com/r/nfl/hot.json?t=hour&limit=25', 
                f'https://www.reddit.com/r/nba/hot.json?t=hour&limit=25',
                f'https://www.reddit.com/r/movies/hot.json?t=hour&limit=25',
                f'https://www.reddit.com/r/gaming/hot.json?t=hour&limit=25',
                f'https://www.reddit.com/r/entertainment/hot.json?t=hour&limit=25'
            ]
            
            for source in reddit_sources:
                try:
                    topics = self.scrape_reddit_with_time_filter(source, hours)
                    all_topics.extend(topics)
                    time.sleep(1)  # Rate limiting
                except Exception as e:
                    self.logger.error(f"Error scraping Reddit {source}: {e}")
            
            # Other sources
            try:
                espn_topics = self.scrape_espn_with_time_filter(hours)
                all_topics.extend(espn_topics)
            except Exception as e:
                self.logger.error(f"Error scraping ESPN: {e}")
                
            try:
                imdb_topics = self.scrape_imdb_with_time_filter(hours)
                all_topics.extend(imdb_topics)
            except Exception as e:
                self.logger.error(f"Error scraping IMDB: {e}")
                
            try:
                gaming_topics = self.scrape_gaming_news_with_time_filter(hours)
                all_topics.extend(gaming_topics)
            except Exception as e:
                self.logger.error(f"Error scraping gaming news: {e}")
                
            try:
                entertainment_topics = self.scrape_entertainment_news_with_time_filter(hours)
                all_topics.extend(entertainment_topics)
            except Exception as e:
                self.logger.error(f"Error scraping entertainment news: {e}")
                
            try:
                trends_topics = self.scrape_google_trends_with_time_filter(hours)
                all_topics.extend(trends_topics)
            except Exception as e:
                self.logger.error(f"Error scraping Google Trends: {e}")
            
            # Check if we have enough quality content
            filtered_topics = self.filter_and_score_content(all_topics)
            if len(filtered_topics) >= 50:
                self.logger.info(f"Found {len(filtered_topics)} quality topics, stopping search")
                break
                
        # Final filtering and scoring
        final_topics = self.filter_and_score_content(all_topics)
        
        # Sort by engagement score and recency
        final_topics.sort(key=lambda x: (x['engagement_score'], x['time_priority']), reverse=True)
        
        # Return top 100
        return final_topics[:100]
        
    def scrape_reddit(self, url: str) -> List[Dict]:
        """Scrape trending topics from Reddit"""
        topics = []
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            for post in data['data']['children'][:3]:  # Top 3 from each subreddit
                post_data = post['data']
                topics.append({
                    'title': post_data['title'],
                    'source': 'Reddit',
                    'url': f"https://reddit.com{post_data['permalink']}",
                    'score': post_data['score'],
                    'category': self.get_reddit_category(url)
                })
        except Exception as e:
            self.logger.error(f"Error scraping Reddit {url}: {e}")
            
        return topics
        
    def get_reddit_category(self, url: str) -> str:
        """Extract category from Reddit URL"""
        if 'r/sports' in url:
            return 'Sports'
        elif 'r/nfl' in url:
            return 'NFL'
        elif 'r/nba' in url:
            return 'NBA'
        elif 'r/movies' in url:
            return 'Movies'
        elif 'r/gaming' in url:
            return 'Gaming'
        elif 'r/entertainment' in url:
            return 'Entertainment'
        return 'General'
        
    def scrape_espn(self) -> List[Dict]:
        """Scrape trending sports stories from ESPN"""
        topics = []
        try:
            response = self.session.get('https://www.espn.com/', timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find trending headlines
            headlines = soup.find_all(['h1', 'h2', 'h3'], class_=re.compile(r'headline|title'))
            
            for headline in headlines[:5]:
                title = headline.get_text(strip=True)
                if title and len(title) > 10:
                    link = headline.find('a')
                    url = link['href'] if link else 'https://espn.com'
                    if not url.startswith('http'):
                        url = urljoin('https://espn.com', url)
                        
                    topics.append({
                        'title': title,
                        'source': 'ESPN',
                        'url': url,
                        'score': 0,
                        'category': 'Sports'
                    })
        except Exception as e:
            self.logger.error(f"Error scraping ESPN: {e}")
            
        return topics
        
    def scrape_imdb(self) -> List[Dict]:
        """Scrape trending movies from IMDB"""
        topics = []
        try:
            response = self.session.get('https://www.imdb.com/chart/moviemeter/', timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find trending movies
            movies = soup.find_all('td', class_='titleColumn')
            
            for movie in movies[:5]:
                title_elem = movie.find('a')
                if title_elem:
                    title = title_elem.get_text(strip=True)
                    url = urljoin('https://imdb.com', title_elem['href'])
                    
                    topics.append({
                        'title': f"Trending Movie: {title}",
                        'source': 'IMDB',
                        'url': url,
                        'score': 0,
                        'category': 'Movies'
                    })
        except Exception as e:
            self.logger.error(f"Error scraping IMDB: {e}")
            
        return topics
        
    def scrape_gaming_news(self) -> List[Dict]:
        """Scrape trending gaming news"""
        topics = []
        try:
            # IGN RSS feed
            feed = feedparser.parse('https://feeds.ign.com/ign/all')
            
            for entry in feed.entries[:3]:
                topics.append({
                    'title': entry.title,
                    'source': 'IGN',
                    'url': entry.link,
                    'score': 0,
                    'category': 'Gaming'
                })
                
        except Exception as e:
            self.logger.error(f"Error scraping gaming news: {e}")
            
        return topics
        
    def scrape_entertainment_news(self) -> List[Dict]:
        """Scrape trending entertainment news"""
        topics = []
        try:
            # Entertainment Weekly RSS
            feed = feedparser.parse('https://ew.com/feed/')
            
            for entry in feed.entries[:3]:
                topics.append({
                    'title': entry.title,
                    'source': 'Entertainment Weekly',
                    'url': entry.link,
                    'score': 0,
                    'category': 'Entertainment'
                })
                
        except Exception as e:
            self.logger.error(f"Error scraping entertainment news: {e}")
            
        return topics
        
    def scrape_google_trends(self) -> List[Dict]:
        """Scrape Google Trends (simplified approach)"""
        topics = []
        try:
            # This is a simplified approach - in practice, you might need more sophisticated methods
            response = self.session.get('https://trends.google.com/trends/trendingsearches/daily', timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Look for trending search terms
            trend_elements = soup.find_all(['span', 'div'], class_=re.compile(r'trend|search'))
            
            for element in trend_elements[:3]:
                text = element.get_text(strip=True)
                if text and len(text) > 3 and len(text) < 50:
                    topics.append({
                        'title': f"Trending: {text}",
                        'source': 'Google Trends',
                        'url': f"https://trends.google.com/trends/explore?q={text}",
                        'score': 0,
                        'category': 'Trending'
                    })
                    
        except Exception as e:
            self.logger.error(f"Error scraping Google Trends: {e}")
            
        return topics
        
    def remove_duplicates(self, topics: List[Dict]) -> List[Dict]:
        """Remove duplicate topics based on title similarity"""
        unique_topics = []
        seen_titles = set()
        
        for topic in topics:
            title_lower = topic['title'].lower()
            # Simple deduplication - check if similar title already exists
            is_duplicate = False
            for seen_title in seen_titles:
                if self.calculate_similarity(title_lower, seen_title) > 0.7:
                    is_duplicate = True
                    break
                    
            if not is_duplicate:
                unique_topics.append(topic)
                seen_titles.add(title_lower)
                
        return unique_topics
        
    def calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate simple text similarity"""
        words1 = set(text1.split())
        words2 = set(text2.split())
        
        if not words1 or not words2:
            return 0.0
            
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union) if union else 0.0
        
    def scrape_reddit_with_time_filter(self, url: str, max_hours: int) -> List[Dict]:
        """Scrape Reddit with time filtering"""
        topics = []
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            cutoff_time = datetime.now() - timedelta(hours=max_hours)
            
            for post in data['data']['children']:
                post_data = post['data']
                
                # Convert Reddit timestamp to datetime
                post_time = datetime.fromtimestamp(post_data['created_utc'])
                
                # Skip if too old
                if post_time < cutoff_time:
                    continue
                    
                # Calculate time priority (newer = higher priority)
                hours_ago = (datetime.now() - post_time).total_seconds() / 3600
                time_priority = max(0, 100 - (hours_ago * 10))  # Decrease priority over time
                
                topic = {
                    'title': post_data['title'],
                    'source': 'Reddit',
                    'url': f"https://reddit.com{post_data['permalink']}",
                    'score': post_data['score'],
                    'comments': post_data.get('num_comments', 0),
                    'category': self.get_reddit_category(url),
                    'posted_time': post_time,
                    'hours_ago': round(hours_ago, 1),
                    'time_priority': time_priority,
                    'engagement_score': 0  # Will be calculated later
                }
                
                topics.append(topic)
                
        except Exception as e:
            self.logger.error(f"Error scraping Reddit with time filter {url}: {e}")
            
        return topics
        
    def scrape_espn_with_time_filter(self, max_hours: int) -> List[Dict]:
        """Scrape ESPN with time filtering"""
        topics = []
        try:
            response = self.session.get('https://www.espn.com/', timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find recent headlines
            headlines = soup.find_all(['h1', 'h2', 'h3'], class_=re.compile(r'headline|title'))
            
            for headline in headlines:
                title = headline.get_text(strip=True)
                if title and len(title) > 10:
                    link = headline.find('a')
                    url = link['href'] if link else 'https://espn.com'
                    if not url.startswith('http'):
                        url = urljoin('https://espn.com', url)
                    
                    # Estimate time (ESPN doesn't provide exact timestamps in main page)
                    hours_ago = random.uniform(0.5, max_hours)  # Random within time window
                    time_priority = max(0, 100 - (hours_ago * 10))
                    
                    topics.append({
                        'title': title,
                        'source': 'ESPN',
                        'url': url,
                        'score': 0,
                        'comments': 0,
                        'category': 'Sports',
                        'posted_time': datetime.now() - timedelta(hours=hours_ago),
                        'hours_ago': round(hours_ago, 1),
                        'time_priority': time_priority,
                        'engagement_score': 0
                    })
                    
        except Exception as e:
            self.logger.error(f"Error scraping ESPN with time filter: {e}")
            
        return topics
        
    def scrape_imdb_with_time_filter(self, max_hours: int) -> List[Dict]:
        """Scrape IMDB with time filtering"""
        topics = []
        try:
            response = self.session.get('https://www.imdb.com/chart/moviemeter/', timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            movies = soup.find_all('td', class_='titleColumn')
            
            for movie in movies:
                title_elem = movie.find('a')
                if title_elem:
                    title = title_elem.get_text(strip=True)
                    url = urljoin('https://imdb.com', title_elem['href'])
                    
                    # Estimate time for trending movies
                    hours_ago = random.uniform(1, max_hours)
                    time_priority = max(0, 100 - (hours_ago * 10))
                    
                    topics.append({
                        'title': f"Trending Movie: {title}",
                        'source': 'IMDB',
                        'url': url,
                        'score': 0,
                        'comments': 0,
                        'category': 'Movies',
                        'posted_time': datetime.now() - timedelta(hours=hours_ago),
                        'hours_ago': round(hours_ago, 1),
                        'time_priority': time_priority,
                        'engagement_score': 0
                    })
                    
        except Exception as e:
            self.logger.error(f"Error scraping IMDB with time filter: {e}")
            
        return topics
        
    def scrape_gaming_news_with_time_filter(self, max_hours: int) -> List[Dict]:
        """Scrape gaming news with time filtering"""
        topics = []
        try:
            feed = feedparser.parse('https://feeds.ign.com/ign/all')
            
            for entry in feed.entries:
                # Parse entry time
                entry_time = datetime(*entry.published_parsed[:6])
                hours_ago = (datetime.now() - entry_time).total_seconds() / 3600
                
                if hours_ago > max_hours:
                    continue
                    
                time_priority = max(0, 100 - (hours_ago * 10))
                
                topics.append({
                    'title': entry.title,
                    'source': 'IGN',
                    'url': entry.link,
                    'score': 0,
                    'comments': 0,
                    'category': 'Gaming',
                    'posted_time': entry_time,
                    'hours_ago': round(hours_ago, 1),
                    'time_priority': time_priority,
                    'engagement_score': 0
                })
                
        except Exception as e:
            self.logger.error(f"Error scraping gaming news with time filter: {e}")
            
        return topics
        
    def scrape_entertainment_news_with_time_filter(self, max_hours: int) -> List[Dict]:
        """Scrape entertainment news with time filtering"""
        topics = []
        try:
            feed = feedparser.parse('https://ew.com/feed/')
            
            for entry in feed.entries:
                entry_time = datetime(*entry.published_parsed[:6])
                hours_ago = (datetime.now() - entry_time).total_seconds() / 3600
                
                if hours_ago > max_hours:
                    continue
                    
                time_priority = max(0, 100 - (hours_ago * 10))
                
                topics.append({
                    'title': entry.title,
                    'source': 'Entertainment Weekly',
                    'url': entry.link,
                    'score': 0,
                    'comments': 0,
                    'category': 'Entertainment',
                    'posted_time': entry_time,
                    'hours_ago': round(hours_ago, 1),
                    'time_priority': time_priority,
                    'engagement_score': 0
                })
                
        except Exception as e:
            self.logger.error(f"Error scraping entertainment news with time filter: {e}")
            
        return topics
        
    def scrape_google_trends_with_time_filter(self, max_hours: int) -> List[Dict]:
        """Scrape Google Trends with time filtering"""
        topics = []
        try:
            response = self.session.get('https://trends.google.com/trends/trendingsearches/daily', timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            trend_elements = soup.find_all(['span', 'div'], class_=re.compile(r'trend|search'))
            
            for element in trend_elements:
                text = element.get_text(strip=True)
                if text and len(text) > 3 and len(text) < 50:
                    hours_ago = random.uniform(0.5, max_hours)
                    time_priority = max(0, 100 - (hours_ago * 10))
                    
                    topics.append({
                        'title': f"Trending: {text}",
                        'source': 'Google Trends',
                        'url': f"https://trends.google.com/trends/explore?q={text}",
                        'score': 0,
                        'comments': 0,
                        'category': 'Trending',
                        'posted_time': datetime.now() - timedelta(hours=hours_ago),
                        'hours_ago': round(hours_ago, 1),
                        'time_priority': time_priority,
                        'engagement_score': 0
                    })
                    
        except Exception as e:
            self.logger.error(f"Error scraping Google Trends with time filter: {e}")
            
        return topics
        
    def filter_and_score_content(self, topics: List[Dict]) -> List[Dict]:
        """Filter and score content based on quality and engagement"""
        filtered_topics = []
        
        for topic in topics:
            title_lower = topic['title'].lower()
            
            # Check exclusion patterns
            should_exclude = False
            for pattern in self.exclude_patterns:
                if re.search(pattern, title_lower):
                    should_exclude = True
                    break
                    
            if should_exclude:
                continue
                
            # Calculate engagement score
            engagement_score = self.calculate_engagement_score(topic)
            topic['engagement_score'] = engagement_score
            
            # Only include topics with decent engagement or high time priority
            if engagement_score >= 30 or topic['time_priority'] >= 80:
                filtered_topics.append(topic)
                
        return filtered_topics
        
    def calculate_engagement_score(self, topic: Dict) -> int:
        """Calculate engagement score based on various factors"""
        score = 0
        title_lower = topic['title'].lower()
        
        # Base score from Reddit upvotes/comments
        if topic['source'] == 'Reddit':
            score += min(topic['score'] / 10, 50)  # Up to 50 points from upvotes
            score += min(topic['comments'] / 5, 30)  # Up to 30 points from comments
            
        # Quality keyword bonus
        for keyword in self.quality_keywords:
            if re.search(keyword, title_lower):
                score += 20
                break
                
        # Time priority bonus
        score += topic['time_priority'] / 5  # Up to 20 points from recency
        
        # Source reliability bonus
        source_bonus = {
            'ESPN': 15,
            'IMDB': 15,
            'IGN': 10,
            'Entertainment Weekly': 10,
            'Google Trends': 5,
            'Reddit': 0  # Already scored above
        }
        score += source_bonus.get(topic['source'], 0)
        
        # Length bonus (not too short, not too long)
        title_length = len(topic['title'])
        if 20 <= title_length <= 100:
            score += 10
            
        return int(score)
