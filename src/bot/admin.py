"""
Admin callback handlers for post approval workflow
"""
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ContextTypes
from telegram.constants import ParseMode
from src.database import SessionLocal
from src.database.crud import PostCRUD
from src.config import settings
from src.bot.keyboards import get_admin_approval_keyboard
from src.scrapers.ai_search_agent import ai_search_agent
from src.scrapers.news_fetcher import fetcher
from src.ai.generator import generator
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle all callback queries from inline keyboards"""
    query = update.callback_query
    await query.answer()

    user = query.from_user
    if user.id != settings.admin_id:
        await query.edit_message_text("❌ Siz admin emassiz.")
        return

    data = query.data
    logger.info(f"Callback received: {data}")

    # Route to appropriate handler
    if data.startswith("approve_"):
        await handle_approve(query, context)
    elif data.startswith("reject_"):
        await handle_reject(query, context)
    elif data.startswith("edit_"):
        await handle_edit(query, context)
    elif data.startswith("regenerate_"):
        await handle_regenerate(query, context)
    elif data.startswith("generate_"):
        await handle_generate_content(query, context)
    elif data == "cancel":
        await query.edit_message_text("❌ Bekor qilindi.")


async def handle_approve(query, context):
    """Handle post approval"""
    try:
        post_id = int(query.data.split("_")[1])

        db = SessionLocal()
        try:
            # Approve the post
            scheduled_time = datetime.now() + timedelta(hours=1)  # Schedule 1 hour from now
            post = PostCRUD.approve(db, post_id, settings.admin_id, scheduled_time)

            if post:
                await query.edit_message_text(
                    f"✅ E'lon tasdiqlandi!\n\n"
                    f"📅 E'lon qilish vaqti: {scheduled_time.strftime('%d.%m.%Y %H:%M')}\n\n"
                    f"E'lon avtomatik ravishda kanalga yuboriladi."
                )

                # Immediately publish to channel
                await publish_to_channel(context, post)

                logger.info(f"✅ Post {post_id} approved by admin")
            else:
                await query.edit_message_text("❌ E'lon topilmadi.")

        finally:
            db.close()

    except Exception as e:
        logger.error(f"❌ Approval failed: {e}")
        await query.edit_message_text(f"❌ Xatolik: {str(e)}")


async def handle_reject(query, context):
    """Handle post rejection"""
    try:
        post_id = int(query.data.split("_")[1])

        db = SessionLocal()
        try:
            post = PostCRUD.reject(db, post_id, settings.admin_id)

            if post:
                await query.edit_message_text(
                    "❌ E'lon rad etildi.\n\n"
                    "E'lon kanalga yuborilmaydi va arxivga saqlanadi."
                )
                logger.info(f"❌ Post {post_id} rejected by admin")
            else:
                await query.edit_message_text("❌ E'lon topilmadi.")

        finally:
            db.close()

    except Exception as e:
        logger.error(f"❌ Rejection failed: {e}")
        await query.edit_message_text(f"❌ Xatolik: {str(e)}")


async def handle_edit(query, context):
    """Handle post edit request"""
    try:
        post_id = int(query.data.split("_")[1])

        await query.edit_message_text(
            f"✏️ E'lon #{post_id}ni tahrirlash uchun yangi matnni yuboring.\n\n"
            f"Yangi matnni yuboring, men uni yangilayman."
        )

        # Store post_id in user context for next message
        context.user_data['editing_post_id'] = post_id

    except Exception as e:
        logger.error(f"❌ Edit handler failed: {e}")
        await query.edit_message_text(f"❌ Xatolik: {str(e)}")


async def handle_regenerate(query, context):
    """Handle content regeneration"""
    try:
        post_id = int(query.data.split("_")[1])

        await query.edit_message_text("🔄 Yangi variant yaratilmoqda...")

        db = SessionLocal()
        try:
            post = PostCRUD.get_by_id(db, post_id)

            if post:
                # Regenerate content based on original source
                if post.source_url and post.source_title:
                    source_text = f"{post.source_title}\n\n{post.source_url}"
                    new_content = await generator.generate_uzbek_content(
                        source_text,
                        content_type=post.type
                    )
                else:
                    # Generate fresh content
                    if post.type == "news":
                        articles = await ai_search_agent.search_latest_ai_news(count=1)
                        if articles:
                            new_content = await generator.generate_uzbek_content(
                                f"{articles[0]['title']}\n\n{articles[0]['summary']}",
                                content_type="news"
                            )
                        else:
                            await query.edit_message_text("❌ Yangilik topilmadi.")
                            return
                    else:
                        await query.edit_message_text("❌ Qayta yaratib bo'lmaydi.")
                        return

                # Update post content
                updated_post = PostCRUD.update_content(db, post_id, new_content)

                message = f"""
🔄 Yangi variant tayyor!

📌 E'lon #{post_id}
Turi: {updated_post.type}

{new_content}
"""
                await query.edit_message_text(
                    message,
                    reply_markup=get_admin_approval_keyboard(post_id)
                )

            else:
                await query.edit_message_text("❌ E'lon topilmadi.")

        finally:
            db.close()

    except Exception as e:
        logger.error(f"❌ Regeneration failed: {e}")
        await query.edit_message_text(f"❌ Xatolik: {str(e)}")


async def handle_generate_content(query, context):
    """Handle manual content generation"""
    try:
        content_type = query.data.split("_")[1]  # news, lesson, tip, prompt

        await query.edit_message_text(f"🔄 {content_type.capitalize()} yaratilmoqda...")

        db = SessionLocal()
        try:
            content = None
            source_url = None
            source_title = None

            if content_type == "news":
                # Use AI search agent to find latest news
                articles = await ai_search_agent.search_latest_ai_news(count=1)

                if articles:
                    article = articles[0]
                    source_text = f"{article['title']}\n\n{article.get('summary', '')}"
                    source_url = article.get('url', '')
                    source_title = article['title']

                    content = await generator.generate_uzbek_content(
                        source_text,
                        content_type="news"
                    )
                else:
                    await query.edit_message_text("❌ Yangilik topilmadi. Qaytadan urinib ko'ring.")
                    return

            elif content_type == "lesson":
                from src.scrapers.sources import EDUCATIONAL_TOPICS
                import random
                topic = random.choice(EDUCATIONAL_TOPICS)
                content = await generator.generate_educational_content(
                    topic['topic_uz'],
                    1,
                    "lesson"
                )

            elif content_type == "tip":
                content = await generator.generate_daily_tip()

            elif content_type == "prompt":
                from src.scrapers.sources import PROMPT_TIPS
                import random
                tip_topic = random.choice(PROMPT_TIPS)
                content = await generator.generate_educational_content(
                    tip_topic,
                    1,
                    "prompt"
                )

            if content:
                # Save to database
                post = PostCRUD.create(
                    db,
                    content=content,
                    post_type=content_type,
                    source_url=source_url,
                    source_title=source_title
                )

                message = f"""
✅ Kontent tayyor!

📌 E'lon #{post.id}
Turi: {content_type}

{content}
"""
                if source_url:
                    message += f"\n🔗 Manba: {source_url}"

                await query.edit_message_text(
                    message,
                    reply_markup=get_admin_approval_keyboard(post.id)
                )

            else:
                await query.edit_message_text("❌ Kontent yaratib bo'lmadi.")

        finally:
            db.close()

    except Exception as e:
        logger.error(f"❌ Content generation failed: {e}")
        await query.edit_message_text(f"❌ Xatolik: {str(e)}")


async def publish_to_channel(context, post):
    """Publish approved post to Telegram channel"""
    try:
        # Add @sirliai at the end
        content_with_channel = post.content.strip() + "\n\n@sirliai"

        # Send to channel
        message = await context.bot.send_message(
            chat_id=settings.channel_id,
            text=content_with_channel,
            parse_mode=ParseMode.HTML
        )

        # Mark as published
        db = SessionLocal()
        try:
            PostCRUD.mark_published(db, post.id)
            logger.info(f"✅ Post {post.id} published to channel")
        finally:
            db.close()

        return message

    except Exception as e:
        logger.error(f"❌ Publishing failed: {e}")
        raise


async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages (for editing posts)"""
    user = update.effective_user

    if user.id != settings.admin_id:
        return

    # Check if user is editing a post
    if 'editing_post_id' in context.user_data:
        post_id = context.user_data['editing_post_id']
        new_content = update.message.text

        db = SessionLocal()
        try:
            updated_post = PostCRUD.update_content(db, post_id, new_content)

            if updated_post:
                message = f"""
✅ E'lon yangilandi!

📌 E'lon #{post_id}

{new_content}
"""
                await update.message.reply_text(
                    message,
                    reply_markup=get_admin_approval_keyboard(post_id)
                )

                # Clear editing state
                del context.user_data['editing_post_id']

                logger.info(f"✅ Post {post_id} updated by admin")
            else:
                await update.message.reply_text("❌ E'lon topilmadi.")

        finally:
            db.close()
