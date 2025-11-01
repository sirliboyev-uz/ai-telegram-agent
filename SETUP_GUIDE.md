# 🚀 Quick Setup Guide - AI Telegram Agent

O'rnatish uchun 5 daqiqa!

## 📦 1. Telegram Bot Yaratish

1. Telegram'da [@BotFather](https://t.me/botfather) ga boring
2. `/newbot` buyrug'ini yuboring
3. Bot nomi va username kiriting
4. Bot token oling (masalan: `1234567890:ABCdefGHIjklMNOpqrSTUvwxYZ`)

**✅ Tayyor:** `TELEGRAM_BOT_TOKEN` ni saqlab qo'ying

## 📢 2. Telegram Channel Sozlash

1. Yangi Telegram channel yarating (public yoki private)
2. Botni channel ga admin qilib qo'shing
3. Channel ID ni oling:
   - Web Telegram'da channel'ga boring
   - URL'dan ID ni ko'ring: `https://web.telegram.org/k/#-1002826984474`
   - `-1002826984474` - bu sizning Channel ID

**✅ Tayyor:** `CHANNEL_ID` allaqachon sozlangan: `-1002826984474`

## 👨‍💼 3. Admin ID

Admin ID allaqachon sozlangan: `1545224574`

Agar boshqa admin kerak bo'lsa:
1. [@userinfobot](https://t.me/userinfobot) ga boring
2. `/start` yuboring
3. Sizning Telegram ID ni ko'ring

## 🤖 4. AI API Keys

### OpenAI (Tavsiya qilinadi)

1. [OpenAI Platform](https://platform.openai.com/) ga kirish
2. API Keys bo'limiga o'ting
3. "Create new secret key" bosing
4. Key ni nusxalab oling

**Narx:** ~$0.01 per 1000 tokens (GPT-4)

### Anthropic Claude (Alternative)

1. [Anthropic Console](https://console.anthropic.com/) ga kirish
2. API Keys yarating
3. Key ni oling

**Narx:** ~$0.015 per 1000 tokens (Claude 3.5)

**✅ Kamida bitta API key kerak!**

## 🔍 5. Bing Search API (Ixtiyoriy)

Yaxshiroq news search uchun:

1. [Azure Portal](https://portal.azure.com/) ga kirish
2. "Bing Search v7" resource yarating
3. Free tier mavjud (1000 calls/month)
4. API key oling

**Agar yo'q bo'lsa:** Bot AI agent orqali news qidiradi (yetarli)

## ⚙️ 6. Loyihani O'rnatish

```bash
# Repository ni clone qiling
cd /path/to/your/projects
git clone <repo-url>
cd ai-telegram-agent

# Virtual environment yarating
python3 -m venv venv
source venv/bin/activate

# Dependencies o'rnating
pip install -r requirements.txt

# .env fayl yarating
cp .env.example .env
nano .env  # yoki vim, code, boshqa editor
```

## 📝 7. .env Faylni To'ldiring

```env
# MUHIM: Bu qatorlarni to'ldiring!
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrSTUvwxYZ

# AI API (kamida bittasi)
OPENAI_API_KEY=sk-proj-xxxxx
# yoki
ANTHROPIC_API_KEY=sk-ant-xxxxx

# Ixtiyoriy: Yaxshiroq search uchun
BING_SEARCH_KEY=your_bing_key_here

# Qolganlar default qiymatda qolishi mumkin
ADMIN_ID=1545224574
CHANNEL_ID=-1002826984474
DAILY_POST_TIME=09:00
TIMEZONE=Asia/Tashkent
```

## 🎬 8. Botni Ishga Tushiring

```bash
python run.py
```

Siz quyidagi xabarlarni ko'rishingiz kerak:

```
🚀 Starting AI Telegram Bot...
✅ Database initialized
✅ Admin initialized: 1545224574
✅ Bot handlers configured
📱 Admin ID: 1545224574
📢 Channel ID: -1002826984474
🕐 Daily post time: 09:00 (Asia/Tashkent)
🤖 Bot is running... Press Ctrl+C to stop
```

## ✅ 9. Test Qiling

1. Telegram'da botingizni toping
2. `/start` yuboring
3. Xush kelibsiz xabarini olishingiz kerak
4. `/generate` buyrug'i bilan test kontent yarating
5. Inline tugmalar bilan tasdiqlang

## 🎉 Tayyor!

Endi bot har kuni soat 09:00 da avtomatik kontent yaratadi!

---

## 🐛 Muammolar?

### Bot javob bermayapti?

```bash
# Bot token to'g'rimi tekshiring
echo $TELEGRAM_BOT_TOKEN

# Loglarni ko'ring
tail -f bot.log
```

### Kontent yaratilmayapti?

```bash
# API keylarni tekshiring
echo $OPENAI_API_KEY

# Python dependencies tekshiring
pip list | grep openai
```

### Database xatolik?

```bash
# Database faylini o'chiring va qayta yarating
rm ai_telegram_bot.db
python run.py
```

---

## 📞 Yordam

Muammolar yoki savollar bo'lsa:
- README.md ni o'qing
- Loglarni tekshiring (`bot.log`)
- GitHub'da issue yarating

**Omad! 🚀**
