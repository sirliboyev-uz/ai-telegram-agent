"""
Telegram inline keyboards for admin interface
"""
from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def get_admin_approval_keyboard(post_id: int) -> InlineKeyboardMarkup:
    """
    Get keyboard for admin to approve/reject posts

    Args:
        post_id: ID of the post to approve/reject

    Returns:
        InlineKeyboardMarkup with approval buttons
    """
    keyboard = [
        [
            InlineKeyboardButton("✅ Tasdiqlash", callback_data=f"approve_{post_id}"),
            InlineKeyboardButton("❌ Rad etish", callback_data=f"reject_{post_id}")
        ],
        [
            InlineKeyboardButton("✏️ Tahrirlash", callback_data=f"edit_{post_id}"),
            InlineKeyboardButton("🔄 Qayta yaratish", callback_data=f"regenerate_{post_id}")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


def get_content_type_keyboard() -> InlineKeyboardMarkup:
    """Get keyboard for selecting content type to generate"""
    keyboard = [
        [
            InlineKeyboardButton("📰 Yangilik", callback_data="generate_news"),
            InlineKeyboardButton("📚 Dars", callback_data="generate_lesson")
        ],
        [
            InlineKeyboardButton("💡 Maslahat", callback_data="generate_tip"),
            InlineKeyboardButton("✨ Prompt", callback_data="generate_prompt")
        ],
        [
            InlineKeyboardButton("❌ Bekor qilish", callback_data="cancel")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


def get_stats_keyboard() -> InlineKeyboardMarkup:
    """Get keyboard for statistics view"""
    keyboard = [
        [
            InlineKeyboardButton("📊 Bugungi statistika", callback_data="stats_today"),
            InlineKeyboardButton("📈 Haftalik", callback_data="stats_week")
        ],
        [
            InlineKeyboardButton("📅 Oylik", callback_data="stats_month"),
            InlineKeyboardButton("🔙 Ortga", callback_data="back")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


def get_schedule_keyboard() -> InlineKeyboardMarkup:
    """Get keyboard for scheduling options"""
    keyboard = [
        [
            InlineKeyboardButton("⏰ Hozir e'lon qilish", callback_data="schedule_now"),
            InlineKeyboardButton("🕐 1 soatdan keyin", callback_data="schedule_1h")
        ],
        [
            InlineKeyboardButton("📅 Ertaga", callback_data="schedule_tomorrow"),
            InlineKeyboardButton("⚙️ Boshqa vaqt", callback_data="schedule_custom")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


def get_confirmation_keyboard(action: str, post_id: int) -> InlineKeyboardMarkup:
    """Get confirmation keyboard for actions"""
    keyboard = [
        [
            InlineKeyboardButton("✅ Ha", callback_data=f"confirm_{action}_{post_id}"),
            InlineKeyboardButton("❌ Yo'q", callback_data=f"cancel_{action}")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)
