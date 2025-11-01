"""
Scrapers module for news fetching
"""
from src.scrapers.news_fetcher import NewsFetcher, fetcher
from src.scrapers.sources import get_active_sources, get_rss_feeds, EDUCATIONAL_TOPICS, PROMPT_TIPS, DAILY_TIPS

__all__ = [
    "NewsFetcher",
    "fetcher",
    "get_active_sources",
    "get_rss_feeds",
    "EDUCATIONAL_TOPICS",
    "PROMPT_TIPS",
    "DAILY_TIPS"
]
