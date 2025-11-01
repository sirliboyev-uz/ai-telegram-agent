"""
AI-powered web search agent for finding latest AI news
Uses OpenAI or Anthropic with web search capabilities
"""
import json
import logging
from typing import List, Dict, Optional
from datetime import datetime
from src.config import settings

logger = logging.getLogger(__name__)


class AISearchAgent:
    """
    AI agent that can search the web and extract AI news
    This uses LLM capabilities to find and summarize relevant news
    """

    def __init__(self):
        """Initialize AI search agent"""
        self.client = None

        # We'll use OpenAI or Anthropic for intelligent news discovery
        if settings.openai_api_key:
            import openai
            openai.api_key = settings.openai_api_key
            self.client = openai
            self.provider = "openai"
            logger.info("✅ AI Search Agent initialized with OpenAI")
        elif settings.anthropic_api_key:
            from anthropic import Anthropic
            self.client = Anthropic(api_key=settings.anthropic_api_key)
            self.provider = "anthropic"
            logger.info("✅ AI Search Agent initialized with Anthropic")

    async def search_latest_ai_news(self, count: int = 3) -> List[Dict]:
        """
        Use AI to search for and extract latest AI news

        Args:
            count: Number of news articles to return

        Returns:
            List of news article dictionaries
        """
        search_prompt = f"""
Bugungi kun: {datetime.now().strftime('%Y-%m-%d')}

Vazifa: Oxirgi 24 soat ichidagi eng muhim va qiziqarli AI yangiliklarini top.

Qidiruv yo'nalishlari:
1. OpenAI, Anthropic, Google, Microsoft'ning yangi e'lonlari
2. Yangi AI modellari va vositalar
3. AI sohasidagi muhim yutuqlar
4. Mashhur AI vositalari yangilanishlari (ChatGPT, Claude, Gemini)
5. AI tadqiqotlari va kashfiyotlar

Natijani JSON formatida ber:
[
  {{
    "title": "Yangilik sarlavhasi (inglizcha)",
    "summary": "Qisqacha mazmun (inglizcha, 2-3 gap)",
    "importance": 1-10 (muhimlik darajasi),
    "category": "product_launch / research / update / breakthrough",
    "source": "Manba nomi",
    "url": "Havola (agar mavjud bo'lsa)"
  }}
]

Top {count} ta eng muhim va qiziqarli yangiliklarni ber.
"""

        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model="gpt-4-turbo-preview",
                    messages=[
                        {
                            "role": "system",
                            "content": "Sen AI yangiliklari bo'yicha mutaxassis agent san. Web'dan eng so'nggi va muhim AI yangiliklarini topib, tizimli ravishda taqdim etasan."
                        },
                        {
                            "role": "user",
                            "content": search_prompt
                        }
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.7
                )

                content = response.choices[0].message.content
                news_data = json.loads(content)

                # Handle both array and object responses
                if isinstance(news_data, dict) and 'news' in news_data:
                    articles = news_data['news']
                elif isinstance(news_data, list):
                    articles = news_data
                else:
                    articles = [news_data]

                logger.info(f"✅ AI Agent found {len(articles)} articles")
                return articles[:count]

            else:  # Anthropic
                message = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=2000,
                    messages=[
                        {
                            "role": "user",
                            "content": search_prompt
                        }
                    ]
                )

                content = message.content[0].text
                # Extract JSON from the response
                if "```json" in content:
                    json_str = content.split("```json")[1].split("```")[0].strip()
                elif "```" in content:
                    json_str = content.split("```")[1].split("```")[0].strip()
                else:
                    json_str = content.strip()

                news_data = json.loads(json_str)

                if isinstance(news_data, dict) and 'news' in news_data:
                    articles = news_data['news']
                elif isinstance(news_data, list):
                    articles = news_data
                else:
                    articles = [news_data]

                logger.info(f"✅ AI Agent found {len(articles)} articles")
                return articles[:count]

        except Exception as e:
            logger.error(f"❌ AI search failed: {e}")
            return []

    async def research_ai_topic(self, topic: str) -> Dict:
        """
        Research a specific AI topic and create educational content

        Args:
            topic: Topic to research (in Uzbek or English)

        Returns:
            Dictionary with research findings
        """
        research_prompt = f"""
Mavzu: {topic}

Ushbu mavzu bo'yicha chuqur tadqiqot o'tkazib, quyidagi ma'lumotlarni ber:

1. Asosiy tushuncha va ta'rif
2. Qanday ishlaydi (sodda tilda)
3. Amaliy foydalanish holatlari
4. So'nggi yangiliklarva rivojlanishlar
5. Foydali misollar

Natijani JSON formatida:
{{
  "topic": "Mavzu nomi",
  "definition": "Ta'rif",
  "how_it_works": "Qanday ishlashi",
  "use_cases": ["holat 1", "holat 2", ...],
  "latest_news": ["yangilik 1", "yangilik 2"],
  "examples": ["misol 1", "misol 2"]
}}
"""

        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model="gpt-4-turbo-preview",
                    messages=[
                        {
                            "role": "system",
                            "content": "Sen AI bo'yicha o'qituvchi va tadqiqotchisan. Murakkab tushunchalarni oddiy va tushunarli qilib tushuntirasаn."
                        },
                        {
                            "role": "user",
                            "content": research_prompt
                        }
                    ],
                    response_format={"type": "json_object"},
                    temperature=0.7
                )

                content = response.choices[0].message.content
                research_data = json.loads(content)

                logger.info(f"✅ Researched topic: {topic}")
                return research_data

            else:  # Anthropic
                message = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=2000,
                    messages=[
                        {
                            "role": "user",
                            "content": research_prompt
                        }
                    ]
                )

                content = message.content[0].text
                if "```json" in content:
                    json_str = content.split("```json")[1].split("```")[0].strip()
                else:
                    json_str = content.strip()

                research_data = json.loads(json_str)
                logger.info(f"✅ Researched topic: {topic}")
                return research_data

        except Exception as e:
            logger.error(f"❌ Topic research failed: {e}")
            return {}


# Global AI search agent
ai_search_agent = AISearchAgent()
