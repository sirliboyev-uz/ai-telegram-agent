"""
CRUD operations for database
"""
from sqlalchemy.orm import Session
from sqlalchemy import desc
from datetime import datetime
from typing import List, Optional
from src.database.models import Post, Admin, ContentTemplate, Analytics


class PostCRUD:
    """Post CRUD operations"""

    @staticmethod
    def create(db: Session, content: str, post_type: str, source_url: Optional[str] = None, source_title: Optional[str] = None) -> Post:
        """Create a new post"""
        post = Post(
            content=content,
            type=post_type,
            status="pending",
            source_url=source_url,
            source_title=source_title
        )
        db.add(post)
        db.commit()
        db.refresh(post)
        return post

    @staticmethod
    def get_by_id(db: Session, post_id: int) -> Optional[Post]:
        """Get post by ID"""
        return db.query(Post).filter(Post.id == post_id).first()

    @staticmethod
    def get_pending(db: Session, limit: int = 10) -> List[Post]:
        """Get pending posts"""
        return db.query(Post).filter(Post.status == "pending").order_by(desc(Post.created_at)).limit(limit).all()

    @staticmethod
    def get_approved(db: Session, limit: int = 10) -> List[Post]:
        """Get approved posts not yet published"""
        return db.query(Post).filter(
            Post.status == "approved",
            Post.published_at.is_(None)
        ).order_by(Post.scheduled_at).limit(limit).all()

    @staticmethod
    def approve(db: Session, post_id: int, admin_id: int, scheduled_at: Optional[datetime] = None) -> Optional[Post]:
        """Approve a post"""
        post = PostCRUD.get_by_id(db, post_id)
        if post:
            post.status = "approved"
            post.admin_id = admin_id
            post.scheduled_at = scheduled_at or datetime.now()
            db.commit()
            db.refresh(post)
        return post

    @staticmethod
    def reject(db: Session, post_id: int, admin_id: int) -> Optional[Post]:
        """Reject a post"""
        post = PostCRUD.get_by_id(db, post_id)
        if post:
            post.status = "rejected"
            post.admin_id = admin_id
            db.commit()
            db.refresh(post)
        return post

    @staticmethod
    def mark_published(db: Session, post_id: int) -> Optional[Post]:
        """Mark post as published"""
        post = PostCRUD.get_by_id(db, post_id)
        if post:
            post.published_at = datetime.now()
            db.commit()
            db.refresh(post)
        return post

    @staticmethod
    def update_content(db: Session, post_id: int, new_content: str) -> Optional[Post]:
        """Update post content"""
        post = PostCRUD.get_by_id(db, post_id)
        if post:
            post.content = new_content
            db.commit()
            db.refresh(post)
        return post


class AdminCRUD:
    """Admin CRUD operations"""

    @staticmethod
    def create_or_update(db: Session, telegram_id: int, username: Optional[str] = None, first_name: Optional[str] = None) -> Admin:
        """Create or update admin"""
        admin = db.query(Admin).filter(Admin.telegram_id == telegram_id).first()
        if admin:
            admin.username = username
            admin.first_name = first_name
        else:
            admin = Admin(telegram_id=telegram_id, username=username, first_name=first_name)
            db.add(admin)
        db.commit()
        db.refresh(admin)
        return admin

    @staticmethod
    def get_by_telegram_id(db: Session, telegram_id: int) -> Optional[Admin]:
        """Get admin by telegram ID"""
        return db.query(Admin).filter(Admin.telegram_id == telegram_id).first()

    @staticmethod
    def is_admin(db: Session, telegram_id: int) -> bool:
        """Check if user is admin"""
        admin = AdminCRUD.get_by_telegram_id(db, telegram_id)
        return admin is not None and admin.is_active


class TemplateCRUD:
    """Content template CRUD operations"""

    @staticmethod
    def get_by_category(db: Session, category: str) -> Optional[ContentTemplate]:
        """Get template by category"""
        return db.query(ContentTemplate).filter(
            ContentTemplate.category == category,
            ContentTemplate.is_active == True
        ).first()

    @staticmethod
    def get_all_active(db: Session) -> List[ContentTemplate]:
        """Get all active templates"""
        return db.query(ContentTemplate).filter(ContentTemplate.is_active == True).all()
