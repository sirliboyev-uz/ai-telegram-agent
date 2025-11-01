"""
Database models for AI Telegram Bot
"""
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from datetime import datetime

Base = declarative_base()


class Post(Base):
    """Content post model"""
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)  # Uzbek content
    type = Column(String(50), nullable=False)  # news, lesson, tip, prompt
    status = Column(String(20), default="pending")  # pending, approved, rejected
    source_url = Column(String(500), nullable=True)  # Original news link
    source_title = Column(String(500), nullable=True)  # Original title

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    scheduled_at = Column(DateTime(timezone=True), nullable=True)
    published_at = Column(DateTime(timezone=True), nullable=True)

    # Admin tracking
    admin_id = Column(Integer, nullable=True)  # Who approved/rejected

    # Analytics
    views = Column(Integer, default=0)
    reactions = Column(Integer, default=0)

    def __repr__(self):
        return f"<Post(id={self.id}, type={self.type}, status={self.status})>"


class Admin(Base):
    """Admin user model"""
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, unique=True, nullable=False)
    username = Column(String(100), nullable=True)
    first_name = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<Admin(telegram_id={self.telegram_id}, username={self.username})>"


class ContentTemplate(Base):
    """Content template for different post types"""
    __tablename__ = "content_templates"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(50), nullable=False)  # news, lesson, tip, prompt
    template_uz = Column(Text, nullable=False)  # Uzbek template text
    description = Column(String(200), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<ContentTemplate(category={self.category}, active={self.is_active})>"


class Analytics(Base):
    """Analytics tracking for posts"""
    __tablename__ = "analytics"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, nullable=False)
    event_type = Column(String(50), nullable=False)  # view, reaction, share
    event_data = Column(Text, nullable=True)  # JSON data
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<Analytics(post_id={self.post_id}, event={self.event_type})>"
