"""
Scheduled tasks for automated content generation and posting
"""
import asyncio
import logging
from datetime import datetime, time
from telegram.ext import ContextTypes
from src.database import SessionLocal
from src.database.crud import PostCRUD
from src.scrapers.ai_search_agent import ai_search_agent
from src.ai.generator import generator
from src.config import settings
from src.bot.keyboards import get_admin_approval_keyboard

logger = logging.getLogger(__name__)


async def generate_daily_content(context: ContextTypes.DEFAULT_TYPE):
    """
    Generate daily AI content (news + educational content)
    This runs automatically every day
    """
    logger.info("🔄 Starting daily content generation...")

    db = SessionLocal()
    try:
        # Determine what type of content to generate today
        today = datetime.now()
        day_of_week = today.weekday()  # 0 = Monday, 6 = Sunday

        content_schedule = {
            0: "news",      # Monday: News
            1: "lesson",    # Tuesday: Lesson
            2: "news",      # Wednesday: News
            3: "tip",       # Thursday: Tip
            4: "news",      # Friday: News
            5: "prompt",    # Saturday: Prompt tips
            6: "lesson"     # Sunday: Lesson
        }

        content_type = content_schedule.get(day_of_week, "news")

        logger.info(f"📅 Today is {today.strftime('%A')}, generating {content_type}")

        # Generate content based on type
        content = None
        source_url = None
        source_title = None

        if content_type == "news":
            # Get latest AI news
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

        elif content_type == "lesson":
            from src.scrapers.sources import EDUCATIONAL_TOPICS

            # Get lesson based on week number
            week_number = today.isocalendar()[1] % len(EDUCATIONAL_TOPICS)
            topic = EDUCATIONAL_TOPICS[week_number]

            content = await generator.generate_educational_content(
                topic['topic_uz'],
                week_number + 1,
                "lesson"
            )

        elif content_type == "tip":
            content = await generator.generate_daily_tip()

        elif content_type == "prompt":
            from src.scrapers.sources import PROMPT_TIPS

            # Rotate through prompt tips
            tip_index = today.timetuple().tm_yday % len(PROMPT_TIPS)
            tip_topic = PROMPT_TIPS[tip_index]

            content = await generator.generate_educational_content(
                tip_topic,
                tip_index + 1,
                "prompt"
            )

        if content:
            # Save to database as pending
            post = PostCRUD.create(
                db,
                content=content,
                post_type=content_type,
                source_url=source_url,
                source_title=source_title
            )

            logger.info(f"✅ Daily content generated: Post #{post.id}")

            # Send to admin for approval
            await send_to_admin_for_approval(context, post)

        else:
            logger.error("❌ Failed to generate daily content")

    except Exception as e:
        logger.error(f"❌ Daily content generation failed: {e}")

    finally:
        db.close()


async def send_to_admin_for_approval(context: ContextTypes.DEFAULT_TYPE, post):
    """Send generated content to admin for approval"""
    try:
        message = f"""
🤖 Yangi kontent tayyor!

📌 E'lon #{post.id}
Turi: {post.type}
Vaqt: {post.created_at.strftime('%d.%m.%Y %H:%M')}

{post.content}
"""

        if post.source_url:
            message += f"\n\n🔗 Manba: {post.source_url}"

        await context.bot.send_message(
            chat_id=settings.admin_id,
            text=message,
            reply_markup=get_admin_approval_keyboard(post.id)
        )

        logger.info(f"✅ Post #{post.id} sent to admin for approval")

    except Exception as e:
        logger.error(f"❌ Failed to send to admin: {e}")


async def publish_approved_posts(context: ContextTypes.DEFAULT_TYPE):
    """
    Check for approved posts and publish them to the channel
    This runs every hour
    """
    logger.info("🔍 Checking for approved posts to publish...")

    db = SessionLocal()
    try:
        # Get approved posts that are ready to publish
        posts = PostCRUD.get_approved(db, limit=5)

        for post in posts:
            # Check if it's time to publish
            if post.scheduled_at and post.scheduled_at <= datetime.now():
                try:
                    # Publish to channel
                    from src.bot.admin import publish_to_channel
                    await publish_to_channel(context, post)

                    logger.info(f"✅ Published post #{post.id} to channel")

                except Exception as e:
                    logger.error(f"❌ Failed to publish post #{post.id}: {e}")

    finally:
        db.close()


def setup_scheduled_jobs(application):
    """Setup all scheduled jobs"""
    job_queue = application.job_queue

    # Parse daily post time
    hour, minute = map(int, settings.daily_post_time.split(':'))
    daily_time = time(hour=hour, minute=minute, tzinfo=settings.tz)

    # Daily content generation
    job_queue.run_daily(
        generate_daily_content,
        time=daily_time,
        name="daily_content_generation"
    )

    # Check for approved posts every hour
    job_queue.run_repeating(
        publish_approved_posts,
        interval=3600,  # 1 hour in seconds
        first=10,  # Start after 10 seconds
        name="publish_approved_posts"
    )

    logger.info(f"✅ Scheduled jobs configured:")
    logger.info(f"  - Daily content generation at {settings.daily_post_time}")
    logger.info(f"  - Publishing check every hour")
