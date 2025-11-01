"""
News sources configuration and management
"""
from typing import List, Dict
from dataclasses import dataclass


@dataclass
class NewsSource:
    """News source configuration"""
    name: str
    url: str
    source_type: str  # rss, api, web
    category: str  # ai_news, research, tools
    enabled: bool = True


# RSS Feed Sources
RSS_SOURCES = [
    NewsSource(
        name="TechCrunch AI",
        url="https://techcrunch.com/tag/artificial-intelligence/feed/",
        source_type="rss",
        category="ai_news"
    ),
    NewsSource(
        name="MIT Technology Review AI",
        url="https://www.technologyreview.com/feed/",
        source_type="rss",
        category="ai_news"
    ),
    NewsSource(
        name="VentureBeat AI",
        url="https://venturebeat.com/category/ai/feed/",
        source_type="rss",
        category="ai_news"
    ),
    NewsSource(
        name="OpenAI Blog",
        url="https://openai.com/blog/rss/",
        source_type="rss",
        category="ai_news"
    ),
    NewsSource(
        name="DeepMind Blog",
        url="https://deepmind.google/blog/rss.xml",
        source_type="rss",
        category="research"
    ),
    NewsSource(
        name="Hugging Face Blog",
        url="https://huggingface.co/blog/feed.xml",
        source_type="rss",
        category="tools"
    )
]


# Popular AI news websites for web scraping
WEB_SOURCES = [
    NewsSource(
        name="AI News",
        url="https://www.artificialintelligence-news.com/",
        source_type="web",
        category="ai_news"
    ),
    NewsSource(
        name="Analytics India Magazine",
        url="https://analyticsindiamag.com/category/artificial-intelligence/",
        source_type="web",
        category="ai_news"
    )
]


# Educational content topics
EDUCATIONAL_TOPICS = [
    {
        "week": 1,
        "topic_uz": "AI nima va u qanday ishlaydi?",
        "topic_en": "What is AI and how does it work?",
        "difficulty": "beginner"
    },
    {
        "week": 2,
        "topic_uz": "ChatGPT va katta til modellari",
        "topic_en": "ChatGPT and Large Language Models",
        "difficulty": "beginner"
    },
    {
        "week": 3,
        "topic_uz": "Prompt Engineering asoslari",
        "topic_en": "Prompt Engineering Fundamentals",
        "difficulty": "intermediate"
    },
    {
        "week": 4,
        "topic_uz": "Kundalik hayotda AI vositalari",
        "topic_en": "AI Tools for Daily Use",
        "difficulty": "beginner"
    },
    {
        "week": 5,
        "topic_uz": "Rasmlar bilan ishlaydigan AI",
        "topic_en": "AI for Image Generation",
        "difficulty": "intermediate"
    },
    {
        "week": 6,
        "topic_uz": "AI va dasturlash",
        "topic_en": "AI for Programming",
        "difficulty": "intermediate"
    },
    {
        "week": 7,
        "topic_uz": "AI etikasi va xavfsizligi",
        "topic_en": "AI Ethics and Safety",
        "difficulty": "intermediate"
    },
    {
        "week": 8,
        "topic_uz": "AI bilan biznes yuritish",
        "topic_en": "AI for Business",
        "difficulty": "advanced"
    }
]


# Prompt engineering tips topics
PROMPT_TIPS = [
    "Aniq va spesifik prompt yozish",
    "Kontekst berish muhimligi",
    "Role-playing texnikasi",
    "Chain of thought prompting",
    "Few-shot learning",
    "Natijani formatlash",
    "Takroriy promptlar",
    "Ijodiy vs aniq javoblar",
    "Xatolardan qochish",
    "Ilg'or prompt strategiyalari"
]


# Daily tips topics
DAILY_TIPS = [
    "ChatGPT'dan yanada yaxshi javob olish",
    "Vaqtni tejash uchun AI",
    "Yozuv uslubini yaxshilash",
    "Tadqiqot uchun AI",
    "Email yozishda AI",
    "O'rganishda AI yordamchisi",
    "AI bilan brainstorming",
    "Ma'lumotlarni tahlil qilish",
    "Prezentatsiya tayyorlash",
    "Tarjima va til o'rganish"
]


def get_active_sources(category: str = None) -> List[NewsSource]:
    """Get active news sources, optionally filtered by category"""
    all_sources = RSS_SOURCES + WEB_SOURCES
    sources = [s for s in all_sources if s.enabled]

    if category:
        sources = [s for s in sources if s.category == category]

    return sources


def get_rss_feeds() -> List[NewsSource]:
    """Get all RSS feed sources"""
    return [s for s in RSS_SOURCES if s.enabled]
