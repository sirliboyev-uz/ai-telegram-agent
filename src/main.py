"""
Main application entry point for AI Telegram Bot
"""
import logging
import sys
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters
)
from src.config import settings
from src.database import init_db, SessionLocal
from src.database.crud import AdminCRUD
from src.bot import (
    start_command,
    help_command,
    generate_command,
    pending_command,
    stats_command,
    error_handler,
    handle_callback,
    handle_text_message
)
from src.scheduler import setup_scheduled_jobs

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=getattr(logging, settings.log_level),
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('bot.log')
    ]
)

logger = logging.getLogger(__name__)


def initialize_admin():
    """Initialize admin user in database"""
    db = SessionLocal()
    try:
        AdminCRUD.create_or_update(
            db,
            telegram_id=settings.admin_id,
            username="admin",
            first_name="Admin"
        )
        logger.info(f"✅ Admin initialized: {settings.admin_id}")
    finally:
        db.close()


def main():
    """Run the bot"""
    logger.info("🚀 Starting AI Telegram Bot...")

    # Initialize database
    init_db()
    logger.info("✅ Database initialized")

    # Initialize admin
    initialize_admin()

    # Create application
    application = Application.builder().token(settings.telegram_bot_token).build()

    # Add command handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("generate", generate_command))
    application.add_handler(CommandHandler("pending", pending_command))
    application.add_handler(CommandHandler("stats", stats_command))

    # Add callback query handler (for inline buttons)
    application.add_handler(CallbackQueryHandler(handle_callback))

    # Add message handler (for editing posts)
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message)
    )

    # Add error handler
    application.add_error_handler(error_handler)

    # Setup scheduled jobs
    setup_scheduled_jobs(application)

    logger.info("✅ Bot handlers configured")
    logger.info(f"📱 Admin ID: {settings.admin_id}")
    logger.info(f"📢 Channel ID: {settings.channel_id}")
    logger.info(f"🕐 Daily post time: {settings.daily_post_time} ({settings.timezone})")

    # Run bot
    logger.info("🤖 Bot is running... Press Ctrl+C to stop")

    application.run_polling(allowed_updates=["message", "callback_query"])


if __name__ == "__main__":
    main()
