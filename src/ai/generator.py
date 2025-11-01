"""
AI content generation using OpenAI and Anthropic APIs
"""
import openai
from anthropic import Anthropic
from typing import Optional, Dict, Any
from src.config import settings
from src.ai.prompts import get_prompt_for_type
import logging

logger = logging.getLogger(__name__)


class AIContentGenerator:
    """AI content generator with support for OpenAI and Anthropic"""

    def __init__(self):
        self.openai_client = None
        self.anthropic_client = None

        # Initialize OpenAI if API key is provided
        if settings.openai_api_key:
            openai.api_key = settings.openai_api_key
            self.openai_client = openai
            logger.info("✅ OpenAI client initialized")

        # Initialize Anthropic if API key is provided
        if settings.anthropic_api_key:
            self.anthropic_client = Anthropic(api_key=settings.anthropic_api_key)
            logger.info("✅ Anthropic client initialized")

    async def generate_uzbek_content(
        self,
        source_text: str,
        content_type: str = "news",
        model: str = "openai"
    ) -> str:
        """
        Generate natural Uzbek content from source text

        Args:
            source_text: Original text (usually in English)
            content_type: Type of content (news, lesson, tip, prompt)
            model: AI model to use (openai or anthropic)

        Returns:
            Generated Uzbek content
        """
        system_prompt = get_prompt_for_type(content_type)

        if model == "openai" and self.openai_client:
            return await self._generate_with_openai(source_text, system_prompt)
        elif model == "anthropic" and self.anthropic_client:
            return await self._generate_with_anthropic(source_text, system_prompt)
        else:
            raise ValueError(f"Model '{model}' not available or not configured")

    async def _generate_with_openai(self, source_text: str, system_prompt: str) -> str:
        """Generate content using OpenAI GPT-4"""
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Quyidagi matnni o'zbek tiliga tabiiy tarjima qil va moslashtirib ber:\n\n{source_text}"}
                ],
                temperature=0.7,
                max_tokens=800
            )
            content = response.choices[0].message.content
            logger.info(f"✅ Generated content with OpenAI ({len(content)} chars)")
            return content
        except Exception as e:
            logger.error(f"❌ OpenAI generation failed: {e}")
            raise

    async def _generate_with_anthropic(self, source_text: str, system_prompt: str) -> str:
        """Generate content using Anthropic Claude"""
        try:
            message = self.anthropic_client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=800,
                system=system_prompt,
                messages=[
                    {
                        "role": "user",
                        "content": f"Quyidagi matnni o'zbek tiliga tabiiy tarjima qil va moslashtirib ber:\n\n{source_text}"
                    }
                ]
            )
            content = message.content[0].text
            logger.info(f"✅ Generated content with Anthropic ({len(content)} chars)")
            return content
        except Exception as e:
            logger.error(f"❌ Anthropic generation failed: {e}")
            raise

    async def generate_educational_content(
        self,
        topic: str,
        lesson_number: int,
        content_type: str = "lesson"
    ) -> str:
        """
        Generate educational content about AI topics

        Args:
            topic: Topic to teach (e.g., "What is AI", "Prompt Engineering")
            lesson_number: Lesson number
            content_type: Type of educational content

        Returns:
            Generated Uzbek educational content
        """
        system_prompt = get_prompt_for_type(content_type)

        user_prompt = f"""
Mavzu: {topic}
Dars raqami: {lesson_number}

Ushbu mavzuda o'zbek tilida qiziqarli va tushunarli dars tayyorla.
Dars boshlovchilar uchun bo'lsin, amaliy misollar va mashqlar bilan.
"""

        try:
            if self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4-turbo-preview",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.7,
                    max_tokens=1000
                )
                content = response.choices[0].message.content
                logger.info(f"✅ Generated lesson: {topic}")
                return content
            elif self.anthropic_client:
                message = self.anthropic_client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=1000,
                    system=system_prompt,
                    messages=[{"role": "user", "content": user_prompt}]
                )
                content = message.content[0].text
                logger.info(f"✅ Generated lesson: {topic}")
                return content
            else:
                raise ValueError("No AI client available")
        except Exception as e:
            logger.error(f"❌ Educational content generation failed: {e}")
            raise

    async def generate_daily_tip(self) -> str:
        """Generate daily AI tip in Uzbek"""
        system_prompt = get_prompt_for_type("tip")

        user_prompt = "Bugun uchun foydali va qiziqarli AI maslahatini yarat. Amaliy va kundalik hayotda qo'llash mumkin bo'lgan maslahat bo'lsin."

        try:
            if self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4-turbo-preview",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.8,
                    max_tokens=600
                )
                content = response.choices[0].message.content
                logger.info("✅ Generated daily tip")
                return content
            elif self.anthropic_client:
                message = self.anthropic_client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=600,
                    system=system_prompt,
                    messages=[{"role": "user", "content": user_prompt}]
                )
                content = message.content[0].text
                logger.info("✅ Generated daily tip")
                return content
            else:
                raise ValueError("No AI client available")
        except Exception as e:
            logger.error(f"❌ Daily tip generation failed: {e}")
            raise


# Global generator instance
generator = AIContentGenerator()
