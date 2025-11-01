# ✅ Deployment Checklist

Botni ishga tushirishdan oldin ushbu checklistni bajaring!

## 📋 Pre-Launch Checklist

### 1. API Keys va Credentials

- [ ] **Telegram Bot Token** olingan
  - [ ] BotFather orqali bot yaratilgan
  - [ ] Token nusxalangan
  - [ ] Bot username yozib qo'yilgan

- [ ] **AI API Key** olingan (kamida bittasi)
  - [ ] OpenAI API key ✅ (Tavsiya)
  - [ ] YOki Anthropic API key

- [ ] **Admin ID** ma'lum
  - [ ] Telegram ID: `1545224574` ✅ (Allaqachon sozlangan)

- [ ] **Channel ID** ma'lum
  - [ ] Channel yaratilgan
  - [ ] Channel ID: `-1002826984474` ✅ (Allaqachon sozlangan)
  - [ ] Bot channel ga admin qilib qo'shilgan

- [ ] **Bing Search Key** (Ixtiyoriy)
  - [ ] Azure account yaratilgan
  - [ ] Bing Search resource yaratilgan
  - [ ] Key olingan

---

### 2. Project Setup

- [ ] **Repository**
  - [ ] Git clone qilingan
  - [ ] To'g'ri directory'da

- [ ] **Python Environment**
  - [ ] Python 3.11+ o'rnatilgan
  - [ ] Virtual environment yaratilgan (`python3 -m venv venv`)
  - [ ] Virtual environment aktivlashtirilgan (`source venv/bin/activate`)

- [ ] **Dependencies**
  - [ ] Requirements o'rnatilgan (`pip install -r requirements.txt`)
  - [ ] Xatoliksiz o'rnatildi

---

### 3. Configuration

- [ ] **.env File**
  - [ ] `.env.example` dan nusxa olingan (`cp .env.example .env`)
  - [ ] `.env` ochilgan tahrirlash uchun

- [ ] **Environment Variables to'ldirilgan:**
  ```bash
  - [ ] TELEGRAM_BOT_TOKEN=your_actual_token
  - [ ] OPENAI_API_KEY=sk-proj-xxxxx (yoki ANTHROPIC_API_KEY)
  - [ ] ADMIN_ID=1545224574 ✅
  - [ ] CHANNEL_ID=-1002826984474 ✅
  - [ ] DAILY_POST_TIME=09:00 ✅
  - [ ] TIMEZONE=Asia/Tashkent ✅
  ```

- [ ] **Optional Settings:**
  - [ ] BING_SEARCH_KEY (agar mavjud bo'lsa)
  - [ ] LOG_LEVEL (default: INFO)
  - [ ] DEBUG (default: False)

---

### 4. Permissions

- [ ] **Telegram Bot Permissions**
  - [ ] Bot channel'da admin
  - [ ] "Post messages" permission yoniq
  - [ ] "Edit messages" permission yoniq

- [ ] **File Permissions**
  - [ ] `run.py` executable (`chmod +x run.py`)
  - [ ] `.env` faqat o'qish uchun (`chmod 600 .env`)

---

### 5. Testing

- [ ] **Initial Test**
  - [ ] Bot ishga tushirilgan (`python run.py`)
  - [ ] Xatoliklar yo'q
  - [ ] Database yaratilgan (`ai_telegram_bot.db`)

- [ ] **Telegram Test**
  - [ ] Bot'ga `/start` yuborilgan
  - [ ] Xush kelibsiz xabari olindi
  - [ ] `/help` ishlamoqda

- [ ] **Content Generation Test**
  - [ ] `/generate` buyrug'i ishladi
  - [ ] Kontent yaratildi
  - [ ] Admin approval keyboard ko'rsatildi

- [ ] **Approval Test**
  - [ ] "Tasdiqlash" tugmasi ishladi
  - [ ] Channel'ga post yuborildi
  - [ ] Post ko'rinmoqda

---

### 6. Production Readiness

- [ ] **Logs**
  - [ ] `bot.log` fayli yaratilmoqda
  - [ ] Log level to'g'ri
  - [ ] Xatoliklar yozilmoqda

- [ ] **Database**
  - [ ] SQLite fayli yaratilgan
  - [ ] Tables yaratilgan
  - [ ] Admin qo'shilgan

- [ ] **Scheduler**
  - [ ] Daily time to'g'ri sozlangan
  - [ ] Timezone to'g'ri
  - [ ] Scheduler jobs yoniq

---

### 7. Security

- [ ] **Secrets Protection**
  - [ ] `.env` file `.gitignore`da
  - [ ] API keys xavfsiz
  - [ ] Hech qayerda public emas

- [ ] **Access Control**
  - [ ] Faqat admin access bor
  - [ ] Channel permissions to'g'ri
  - [ ] Bot token maxfiy

---

### 8. Monitoring

- [ ] **Logging Setup**
  - [ ] Console output yoniq
  - [ ] File logging yoniq
  - [ ] Error tracking ishlayapti

- [ ] **Health Checks**
  - [ ] Bot ishlamoqda
  - [ ] API'lar javob bermoqda
  - [ ] Database accessible

---

### 9. Documentation

- [ ] **Read Documentation**
  - [ ] README.md o'qilgan
  - [ ] SETUP_GUIDE.md ko'rib chiqilgan
  - [ ] API_KEYS_GUIDE.md tushunilgan

- [ ] **Backup Plan**
  - [ ] Database backup strategiyasi
  - [ ] `.env` file backup
  - [ ] Recovery plan

---

### 10. Launch

- [ ] **Final Checks**
  - [ ] Barcha testlar passed
  - [ ] Hech qanday error yo'q
  - [ ] Admin xabar ola olyapti
  - [ ] Channel'ga post qilinyapti

- [ ] **Production Mode**
  - [ ] DEBUG=False
  - [ ] LOG_LEVEL=INFO
  - [ ] Scheduler yoniq

---

## 🚀 Launch Commands

### Local Development
```bash
# Activate virtual environment
source venv/bin/activate

# Run bot
python run.py
```

### Production (Screen)
```bash
# Start in screen
screen -S telegram-bot
source venv/bin/activate
python run.py

# Detach: Ctrl+A, D
# Reattach: screen -r telegram-bot
```

### Production (Systemd)
```bash
# Enable service
sudo systemctl enable ai-telegram-bot

# Start service
sudo systemctl start ai-telegram-bot

# Check status
sudo systemctl status ai-telegram-bot

# View logs
sudo journalctl -u ai-telegram-bot -f
```

---

## 📊 Post-Launch Monitoring

### Day 1
- [ ] Bot ishlayapti
- [ ] Daily content generated
- [ ] Admin approval ishladi
- [ ] Channel post successful

### Week 1
- [ ] 7 kun muvaffaqiyatli ishladi
- [ ] Barcha content types tested
- [ ] No critical errors
- [ ] API costs acceptable

### Month 1
- [ ] 30 kun uptime
- [ ] Approval rate >70%
- [ ] Channel engagement good
- [ ] Costs within budget

---

## 🆘 Emergency Contacts

### Bot Not Responding
```bash
# Check if running
ps aux | grep python

# Check logs
tail -f bot.log

# Restart
python run.py
```

### API Errors
- Check API key validity
- Check API quota/credits
- Check internet connection

### Database Issues
- Backup database first
- Check file permissions
- Recreate if corrupted

---

## ✅ Launch Approval

**Signed off by:**

- [ ] Developer: _________________
- [ ] Admin: _________________
- [ ] Date: _________________

**Status:**
- [ ] ✅ Ready for Production
- [ ] ⚠️ Needs Review
- [ ] ❌ Not Ready

---

**Good luck! 🚀 Omad tilaymiz!**
