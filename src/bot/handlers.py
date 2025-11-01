"""
Telegram bot command handlers
"""
from telegram import Update
from telegram.ext import ContextTypes
from telegram.constants import ParseMode
from src.database import SessionLocal
from src.database.crud import PostCRUD, AdminCRUD
from src.config import settings
from src.bot.keyboards import (
    get_admin_approval_keyboard,
    get_content_type_keyboard,
    get_stats_keyboard
)
import logging

logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user = update.effective_user

    # Check if user is admin
    if user.id != settings.admin_id:
        await update.message.reply_text(
            "❌ Kechirasiz, siz bu botdan foydalana olmaysiz.\n"
            "Bu bot faqat admin uchun mo'ljallangan."
        )
        return

    # Create or update admin in database
    db = SessionLocal()
    try:
        AdminCRUD.create_or_update(
            db,
            telegram_id=user.id,
            username=user.username,
            first_name=user.first_name
        )
    finally:
        db.close()

    welcome_message = f"""
👋 Salom, {user.first_name}!

Men AI Yangiliklari botiman. Men har kuni sun'iy intellekt haqida qiziqarli yangiliklar va foydali ma'lumotlar tayyorlayman.

📝 Imkoniyatlar:
/generate - Yangi kontent yaratish
/pending - Kutayotgan e'lonlar
/stats - Statistika
/help - Yordam

🤖 Men avtomatik ravishda har kuni kontent tayyorlayman. Siz uni ko'rib chiqib, tasdiqlaysiz yoki rad etasiz.
"""

    await update.message.reply_text(welcome_message)
    logger.info(f"✅ Admin started bot: {user.username}")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_text = """
📖 Buyruqlar ro'yxati:

/start - Botni ishga tushirish
/generate - Yangi kontent yaratish
/pending - Kutayotgan e'lonlar
/stats - Statistika ko'rish
/help - Bu yordam

🔄 Avtomatik rejim:
Bot har kuni soat 09:00 da avtomatik yangilik tayyorlaydi. Siz Telegram orqali ko'rib chiqib, tasdiqlaysiz.

✅ Tasdiqlash:
- ✅ Tasdiqlash - Kanalga e'lon qilish
- ❌ Rad etish - E'lon qilinmaydi
- ✏️ Tahrirlash - Matnni o'zgartirish
- 🔄 Qayta yaratish - Yangi variant

📊 Statistika:
Tasdiqlanganlar, rad etilganlar va umumiy ko'rsatkichlarni ko'rish mumkin.
"""

    await update.message.reply_text(help_text)


async def generate_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /generate command - manual content generation"""
    user = update.effective_user

    if user.id != settings.admin_id:
        return

    await update.message.reply_text(
        "📝 Qanday kontent yaratishni xohlaysiz?",
        reply_markup=get_content_type_keyboard()
    )


async def pending_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /pending command - show pending posts"""
    user = update.effective_user

    if user.id != settings.admin_id:
        return

    db = SessionLocal()
    try:
        pending_posts = PostCRUD.get_pending(db, limit=5)

        if not pending_posts:
            await update.message.reply_text("✅ Hozircha kutayotgan e'lonlar yo'q.")
            return

        await update.message.reply_text(f"📋 Kutayotgan e'lonlar: {len(pending_posts)}")

        for post in pending_posts:
            message = f"""
📌 E'lon #{post.id}
Turi: {post.type}
Yaratilgan: {post.created_at.strftime('%d.%m.%Y %H:%M')}

{post.content}
"""
            if post.source_url:
                message += f"\n🔗 Manba: {post.source_url}"

            await update.message.reply_text(
                message,
                reply_markup=get_admin_approval_keyboard(post.id),
                parse_mode=ParseMode.HTML
            )

    finally:
        db.close()


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /stats command - show statistics"""
    user = update.effective_user

    if user.id != settings.admin_id:
        return

    db = SessionLocal()
    try:
        from sqlalchemy import func
        from src.database.models import Post

        # Get statistics
        total = db.query(func.count(Post.id)).scalar()
        approved = db.query(func.count(Post.id)).filter(Post.status == "approved").scalar()
        rejected = db.query(func.count(Post.id)).filter(Post.status == "rejected").scalar()
        pending = db.query(func.count(Post.id)).filter(Post.status == "pending").scalar()
        published = db.query(func.count(Post.id)).filter(Post.published_at.isnot(None)).scalar()

        approval_rate = (approved / total * 100) if total > 0 else 0

        stats_message = f"""
📊 Statistika

📝 Jami e'lonlar: {total}
✅ Tasdiqlangan: {approved}
❌ Rad etilgan: {rejected}
⏳ Kutayotgan: {pending}
📢 E'lon qilingan: {published}

📈 Tasdiqlash darajasi: {approval_rate:.1f}%
"""

        await update.message.reply_text(stats_message)

    finally:
        db.close()


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors"""
    logger.error(f"Update {update} caused error {context.error}")

    if update and update.effective_message:
        await update.effective_message.reply_text(
            "❌ Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring."
        )
