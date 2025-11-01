"""
AI module for content generation
"""
from src.ai.generator import AIContentGenerator, generator
from src.ai.prompts import get_prompt_for_type

__all__ = ["AIContentGenerator", "generator", "get_prompt_for_type"]
