"""
News fetching using web search and AI agents
"""
import requests
from typing import List, Dict, Optional
from datetime import datetime, timedelta
import logging
from src.config import settings

logger = logging.getLogger(__name__)


class NewsFetcher:
    """Fetch latest AI news using web search APIs"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })

    def search_google_news(self, query: str = "artificial intelligence news", days: int = 1) -> List[Dict]:
        """
        Search Google for latest AI news using SerpAPI or similar

        Args:
            query: Search query
            days: News from last N days

        Returns:
            List of news articles
        """
        # Using SerpAPI (requires API key)
        # Alternative: Bing News Search API, Google Custom Search API

        try:
            # For now, we'll use a web scraping approach or API
            # You can integrate SerpAPI, Bing News API, or similar services

            # Placeholder implementation - replace with actual API
            articles = []

            # Example: Using Bing News Search API
            if hasattr(settings, 'bing_search_key'):
                articles = self._search_bing_news(query, days)
            else:
                # Fallback to manual search queries
                articles = self._fallback_search(query)

            return articles

        except Exception as e:
            logger.error(f"❌ Search failed: {e}")
            return []

    def _search_bing_news(self, query: str, days: int = 1) -> List[Dict]:
        """Search using Bing News Search API"""
        # Bing News Search API endpoint
        url = "https://api.bing.microsoft.com/v7.0/news/search"

        headers = {
            "Ocp-Apim-Subscription-Key": getattr(settings, 'bing_search_key', '')
        }

        params = {
            "q": query,
            "count": 10,
            "freshness": "Day" if days == 1 else "Week",
            "mkt": "en-US"
        }

        try:
            response = self.session.get(url, headers=headers, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()
            articles = []

            for item in data.get('value', []):
                article = {
                    'title': item.get('name', ''),
                    'link': item.get('url', ''),
                    'summary': item.get('description', ''),
                    'published': item.get('datePublished', ''),
                    'source': item.get('provider', [{}])[0].get('name', 'Unknown'),
                    'category': 'ai_news'
                }
                articles.append(article)

            logger.info(f"✅ Found {len(articles)} articles via Bing News")
            return articles

        except Exception as e:
            logger.error(f"❌ Bing News search failed: {e}")
            return []

    def _fallback_search(self, query: str) -> List[Dict]:
        """
        Fallback method using predefined high-quality sources
        This fetches directly from known AI news sites
        """
        articles = []

        # High-quality AI news sources to check
        sources = [
            {
                "name": "OpenAI Blog",
                "url": "https://openai.com/news/",
                "selector": "article"
            },
            {
                "name": "Anthropic News",
                "url": "https://www.anthropic.com/news",
                "selector": "article"
            },
            {
                "name": "Google AI Blog",
                "url": "https://blog.google/technology/ai/",
                "selector": "article"
            }
        ]

        # For production, implement proper web scraping here
        # or use RSS feeds as backup

        return articles

    def get_trending_ai_news(self, count: int = 3) -> List[Dict]:
        """
        Get trending AI news articles

        Args:
            count: Number of articles to return

        Returns:
            List of top AI news articles
        """
        queries = [
            "OpenAI latest news",
            "Claude AI Anthropic news",
            "Google Gemini AI",
            "ChatGPT updates",
            "artificial intelligence breakthrough"
        ]

        all_articles = []

        for query in queries[:2]:  # Search top 2 queries
            articles = self.search_google_news(query, days=1)
            all_articles.extend(articles)

        # Deduplicate by title similarity
        unique_articles = self._deduplicate_articles(all_articles)

        # Sort by relevance and recency
        sorted_articles = self._rank_articles(unique_articles)

        return sorted_articles[:count]

    def _deduplicate_articles(self, articles: List[Dict]) -> List[Dict]:
        """Remove duplicate articles"""
        seen_titles = set()
        unique = []

        for article in articles:
            title_lower = article['title'].lower()
            if title_lower not in seen_titles:
                seen_titles.add(title_lower)
                unique.append(article)

        return unique

    def _rank_articles(self, articles: List[Dict]) -> List[Dict]:
        """Rank articles by importance and recency"""
        # Simple scoring algorithm
        important_keywords = [
            'gpt', 'claude', 'gemini', 'openai', 'anthropic',
            'google', 'breakthrough', 'release', 'launch'
        ]

        for article in articles:
            score = 0
            title_lower = article['title'].lower()

            # Boost score for important keywords
            for keyword in important_keywords:
                if keyword in title_lower:
                    score += 2

            article['score'] = score

        # Sort by score (descending)
        articles.sort(key=lambda x: x.get('score', 0), reverse=True)

        return articles

    def search_specific_topic(self, topic: str, count: int = 1) -> List[Dict]:
        """
        Search for specific AI topic

        Args:
            topic: Topic to search (e.g., "prompt engineering", "AI safety")
            count: Number of results

        Returns:
            List of articles about the topic
        """
        query = f"{topic} artificial intelligence"
        articles = self.search_google_news(query, days=7)

        return articles[:count]


# Global fetcher instance
fetcher = NewsFetcher()
