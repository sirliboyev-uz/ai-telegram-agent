# 🤖 AI Telegram Agent

Avtomatik AI yangiliklari va ta'lim kontenti yaratuvchi Telegram bot. Har kuni sun'iy intellekt haqida qiziqarli yangiliklar, darslar va maslahatlarni o'zbek tilida tayyorlaydi.

## ✨ Asosiy Imkoniyatlar

- 🔍 **AI Qidiruv Agent**: Real-time web qidiruv orqali eng so'nggi AI yangiliklarini topadi
- 🌐 **Tabiiy O'zbek Tili**: LLM yordamida robot emas, inson kabi tabiiy matn yaratadi
- 👨‍💼 **Admin Tasdiqlash**: Har bir kontent admin tomonidan ko'rib chiqiladi
- ⏰ **Avtomatik Rejalashtirish**: Har kuni belgilangan vaqtda avtomatik kontent yaratadi
- 📚 **Ko'p Turdagi Kontent**: Yangiliklar, darslar, maslahatlar, prompt tips
- 📊 **Statistika**: Tasdiqlanganlar, rad etilganlar va boshqa ko'rsatkichlar

## 🏗️ Arxitektura

```
News Search → AI Agent → Content Generation → Admin Review → Channel Publishing
     ↓            ↓              ↓                  ↓              ↓
Bing/Google   OpenAI/Claude  Natural Uzbek    Telegram UI   Scheduled Post
```

## 📋 Talablar

- Python 3.11+
- Telegram Bot Token ([BotFather](https://t.me/botfather) orqali oling)
- OpenAI API Key yoki Anthropic API Key
- (Ixtiyoriy) Bing Search API Key - yaxshiroq qidiruv uchun

## ⚙️ O'rnatish

### 1. Repositoryni Clone qiling

```bash
git clone <repository-url>
cd ai-telegram-agent
```

### 2. Virtual Environment yarating

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows
```

### 3. Kerakli kutubxonalarni o'rnating

```bash
pip install -r requirements.txt
```

### 4. Environment o'zgaruvchilarini sozlang

`.env` fayl yarating (`.env.example` dan nusxa oling):

```bash
cp .env.example .env
```

`.env` faylini tahrirlang:

```env
# Telegram Bot Token (BotFather dan olingan)
TELEGRAM_BOT_TOKEN=your_bot_token_here

# Admin va Kanal ID'lari (allaqachon sozlangan)
ADMIN_ID=1545224574
CHANNEL_ID=-1002826984474

# AI API Keys (kamida bittasi kerak)
OPENAI_API_KEY=your_openai_api_key_here
# yoki
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Ixtiyoriy: Yaxshiroq news search uchun
BING_SEARCH_KEY=your_bing_search_key_here

# Boshqa sozlamalar
DAILY_POST_TIME=09:00
TIMEZONE=Asia/Tashkent
```

### 5. Botni ishga tushiring

```bash
python run.py
```

## 🎮 Foydalanish

### Admin Buyruqlari

Bot ishga tushgandan keyin, admin sifatida quyidagi buyruqlardan foydalanishingiz mumkin:

- `/start` - Botni boshlash va xush kelibsiz xabarini ko'rish
- `/generate` - Qo'lda kontent yaratish (yangilik, dars, maslahat, prompt)
- `/pending` - Kutayotgan (pending) e'lonlarni ko'rish
- `/stats` - Statistikani ko'rish
- `/help` - Yordam va barcha buyruqlarni ko'rish

### Avtomatik Rejim

Bot har kuni soat 09:00 da avtomatik ravishda yangi kontent yaratadi va admin ga yuboradi:

**Haftalik Jadval:**
- **Dushanba**: AI Yangilik
- **Seshanba**: Dars
- **Chorshanba**: AI Yangilik
- **Payshanba**: Maslahat
- **Juma**: AI Yangilik
- **Shanba**: Prompt Tips
- **Yakshanba**: Dars

### Admin Tasdiqlash Jarayoni

1. Bot kontent yaratadi va admin ga yuboradi
2. Admin inline tugmalar orqali harakat qiladi:
   - ✅ **Tasdiqlash** - Kanalga e'lon qilinadi
   - ❌ **Rad etish** - E'lon qilinmaydi, arxivga saqlanadi
   - ✏️ **Tahrirlash** - Matnni o'zgartirish
   - 🔄 **Qayta yaratish** - Yangi variant yaratish

## 📁 Loyiha Tuzilishi

```
ai-telegram-agent/
├── src/
│   ├── ai/                    # AI content generation
│   │   ├── generator.py       # OpenAI/Anthropic integration
│   │   └── prompts.py         # Natural Uzbek prompts
│   │
│   ├── bot/                   # Telegram bot logic
│   │   ├── handlers.py        # Command handlers
│   │   ├── admin.py           # Admin approval workflow
│   │   └── keyboards.py       # Inline keyboards
│   │
│   ├── database/              # Database models and CRUD
│   │   ├── models.py          # SQLAlchemy models
│   │   └── crud.py            # Database operations
│   │
│   ├── scrapers/              # News fetching
│   │   ├── ai_search_agent.py # AI-powered web search
│   │   ├── news_fetcher.py    # News aggregation
│   │   └── sources.py         # Content sources config
│   │
│   ├── scheduler/             # Automated tasks
│   │   └── tasks.py           # Daily content generation
│   │
│   ├── config.py              # Configuration management
│   └── main.py                # Application entry point
│
├── requirements.txt           # Python dependencies
├── .env.example               # Environment variables template
├── run.py                     # Application launcher
└── README.md                  # This file
```

## 🔧 Sozlamalar

### Daily Post Time

`.env` faylida `DAILY_POST_TIME` ni o'zgartirish orqali avtomatik kontent yaratish vaqtini sozlash mumkin:

```env
DAILY_POST_TIME=09:00  # 09:00 da har kuni
TIMEZONE=Asia/Tashkent
```

### AI Model Tanlash

Defaultda OpenAI ishlatiladi (agar API key mavjud bo'lsa). Anthropic Claude'dan foydalanish uchun `ANTHROPIC_API_KEY` ni qo'shing.

### News Search

Yaxshiroq news search uchun Bing Search API key qo'shing:

```env
BING_SEARCH_KEY=your_key_here
```

Agar Bing API yo'q bo'lsa, bot AI agent orqali news qidiradi (LLM knowledge base).

## 🎯 Kontent Turlari

### 1. Yangiliklar (News)
AI sohasidagi eng so'nggi yangiliklarni topib, o'zbek tiliga tabiiy tarjima qiladi.

### 2. Darslar (Lessons)
AI haqida bosqichma-bosqich o'rgatuvchi darslar. Mavzular: "AI nima?", "ChatGPT", "Prompt Engineering" va boshqalar.

### 3. Maslahatlar (Tips)
Kundalik hayotda AI'dan foydalanish bo'yicha amaliy maslahatlar.

### 4. Prompt Tips
ChatGPT va boshqa AI'lardan yaxshi natija olish yo'llari.

## 📊 Database

SQLite database ishlatiladi. Quyidagi jadvallar mavjud:

- **posts** - Barcha yaratilgan kontentlar
- **admins** - Admin foydalanuvchilar
- **content_templates** - Kontent shablonlari
- **analytics** - Statistika ma'lumotlari

## 🚀 Production Deployment

### Serverda ishlatish

1. VPS/Cloud server oling (DigitalOcean, AWS, Heroku)
2. Python 3.11+ o'rnating
3. Repository'ni clone qiling
4. `.env` faylini sozlang
5. `screen` yoki `tmux` ichida botni ishga tushiring:

```bash
screen -S telegram-bot
python run.py
# Ctrl+A, D - screen'dan chiqish
```

### Systemd Service (Linux)

`/etc/systemd/system/ai-telegram-bot.service`:

```ini
[Unit]
Description=AI Telegram Bot
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/path/to/ai-telegram-agent
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/python run.py
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable ai-telegram-bot
sudo systemctl start ai-telegram-bot
sudo systemctl status ai-telegram-bot
```

### Docker (Kelajakda)

Docker support qo'shilishi rejalashtirilgan.

## 🐛 Troubleshooting

### Bot ishlamayapti?

1. `.env` faylini tekshiring - barcha kerakli o'zgaruvchilar to'ldirilganmi?
2. Telegram Bot Token to'g'rimi?
3. `bot.log` faylini ko'rib chiqing

### Kontent yaratilmayapti?

1. OpenAI yoki Anthropic API key to'g'rimi?
2. API quota tugagan bo'lishi mumkin
3. Internet aloqasi mavjudmi?

### Admin xabar ololmayapti?

1. `ADMIN_ID` to'g'rimi? (Telegram ID)
2. Bot bilan `/start` qildingizmi?

## 📝 To-Do / Kelajak Rejalar

- [ ] Web dashboard admin uchun
- [ ] Ko'proq til qo'llab-quvvatlash
- [ ] A/B testing kontent uchun
- [ ] Foydalanuvchi feedback tizimi
- [ ] Analytics va insights
- [ ] Multi-admin support
- [ ] Docker containerization

## 📄 License

MIT License

## 👨‍💻 Muallif

AI Telegram Bot - Uzbekistan's AI News Channel

---

**Savollar yoki muammolar uchun:**
- Issue yarating GitHub'da
- Admin bilan bog'laning

**Omad tilaymiz! 🚀**
