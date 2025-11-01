# 🔑 API Keys Olish Bo'yicha Batafsil Qo'llanma

## 1. 🤖 OpenAI API Key (Tavsiya)

### Nima uchun OpenAI?
- GPT-4 Turbo - eng kuchli til modeli
- Juda yaxshi o'zbek tili qo'llab-quvvatlash
- Ko'proq natural content generation
- Arzon narxlar ($0.01 per 1K tokens)

### Qanday Olish?

#### Qadam 1: Ro'yxatdan O'tish
1. [platform.openai.com](https://platform.openai.com/) ga o'ting
2. "Sign up" tugmasini bosing
3. Email yoki Google akkaunt bilan ro'yxatdan o'ting
4. Email tasdiqlash

#### Qadam 2: Billing Sozlash
1. Dashboard'da "Settings" → "Billing" ga o'ting
2. "Add payment method" bosing
3. Kredit karta ma'lumotlarini kiriting
4. Minimal $5 qo'shing (auto-recharge sozlash mumkin)

#### Qadam 3: API Key Yaratish
1. "API Keys" bo'limiga o'ting
2. "Create new secret key" tugmasini bosing
3. Nom bering (masalan: "Telegram Bot")
4. Key ni nusxalab oling: `sk-proj-xxxxxxxxxx`

⚠️ **MUHIM:** Key ni faqat bir marta ko'rasiz! Xavfsiz joyga saqlang.

#### Qadam 4: Limits Sozlash (Ixtiyoriy)
1. "Limits" bo'limiga o'ting
2. Oylik limitni sozlang (masalan: $10)
3. Email bildirishnomalarni yoqing

### Narxlar (2024)
- GPT-4 Turbo: $0.01 / 1K tokens (input), $0.03 / 1K tokens (output)
- GPT-3.5 Turbo: $0.0015 / 1K tokens (input), $0.002 / 1K tokens (output)

**Bir kuni ~3-5 post = ~$0.30-0.50/oy** 💰

---

## 2. 🧠 Anthropic Claude API Key (Alternative)

### Nima uchun Claude?
- Claude 3.5 Sonnet - juda aqlli va natural
- Uzunroq context window (200K tokens)
- Yaxshi reasoning va analiz

### Qanday Olish?

#### Qadam 1: Ro'yxatdan O'tish
1. [console.anthropic.com](https://console.anthropic.com/) ga o'ting
2. "Sign Up" tugmasini bosing
3. Email va parol kiriting
4. Email tasdiqlang

#### Qadam 2: Billing
1. Console'da "Plans & Billing" ga o'ting
2. "Add credit" tugmasini bosing
3. Kredit karta qo'shing
4. $5+ qo'shing

#### Qadam 3: API Key
1. "API Keys" ga o'ting
2. "Create Key" tugmasini bosing
3. Key ni nusxalab oling: `sk-ant-xxxxxxxxxx`

### Narxlar (2024)
- Claude 3.5 Sonnet: $0.003 / 1K tokens (input), $0.015 / 1K tokens (output)

**Bir kuni ~3-5 post = ~$0.40-0.60/oy** 💰

---

## 3. 🔍 Bing Search API Key (Ixtiyoriy)

### Nima uchun kerak?
- Real-time web search
- Eng so'nggi AI yangiliklari
- 1000 free calls/month

### Qanday Olish?

#### Qadam 1: Azure Account
1. [portal.azure.com](https://portal.azure.com/) ga o'ting
2. Microsoft account bilan kirish
3. Free trial boshlash (kredit karta kerak, lekin $200 free credit)

#### Qadam 2: Bing Search Resource
1. "Create a resource" tugmasini bosing
2. "Bing Search v7" ni qidiring
3. "Create" bosing
4. Resource group va nom bering
5. Pricing tier: **F1 (Free)** ni tanlang
6. "Review + create" → "Create"

#### Qadam 3: API Key
1. Resource deploy bo'lgandan keyin "Go to resource"
2. "Keys and Endpoint" bo'limiga o'ting
3. "KEY 1" ni nusxalab oling

### Narxlar
- **Free tier:** 1000 transactions/month
- Paid: $3 per 1000 transactions

**Bizning bot uchun free tier yetarli!** 🎉

---

## 4. 🤖 Telegram Bot Token

### Qanday Olish?

#### Qadam 1: BotFather
1. Telegram'da [@BotFather](https://t.me/botfather) ni toping
2. `/start` yuboring
3. `/newbot` buyrug'ini yuboring

#### Qadam 2: Bot Yaratish
4. Bot nomini kiriting (masalan: "AI News UZ")
5. Bot username kiriting (masalan: "ai_news_uz_bot")
6. Token oling: `1234567890:ABCdefGHIjklMNOpqrSTUvwxYZ`

#### Qadam 3: Sozlash (Ixtiyoriy)
7. `/setdescription` - Bot tavsifi
8. `/setabouttext` - Bot haqida
9. `/setuserpic` - Bot rasmi

---

## 💡 Maslahatlar

### ✅ Xavfsizlik

1. **API keylarni HECH QACHON GitHub'ga yuklang!**
   ```bash
   # .gitignore faylida:
   .env
   ```

2. **Environment variables ishlatish:**
   ```bash
   # .env faylda saqlang
   OPENAI_API_KEY=sk-proj-xxxxx
   ```

3. **Keylarni muntazam almashtiring**

### 💰 Xarajatlarni Nazorat Qilish

1. **Oylik limit qo'ying:**
   - OpenAI: Settings → Limits → $10/month
   - Anthropic: Plans → Set monthly limit

2. **Email alerts yoqing:**
   - 50%, 75%, 90% ishlatilganda xabar olish

3. **Monitoring:**
   - Har hafta usage'ni tekshiring
   - Unexpected spikes uchun

### 🎯 Qaysi API Tanlash?

| Feature | OpenAI GPT-4 | Anthropic Claude | Tavsilya |
|---------|-------------|-----------------|-----------|
| **O'zbek tili** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | OpenAI |
| **Narx** | $$ | $$$ | OpenAI |
| **Speed** | ⚡⚡⚡ | ⚡⚡ | OpenAI |
| **Quality** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Ikkalasi ham |
| **Context** | 128K | 200K | Claude |

**Bizning bot uchun:** **OpenAI GPT-4 Turbo** tavsiya qilinadi! 🏆

---

## 🆘 Muammolar?

### OpenAI "Quota exceeded"

**Sabab:** Free tier tugagan yoki billing sozlanmagan

**Yechim:**
1. Billing ga o'ting
2. Payment method qo'shing
3. $5+ qo'shing

### Bing Search ishlamayapti

**Sabab:** Free tier limitga yetdingiz (1000/month)

**Yechim:**
1. Bot AI agent orqali ishlaydi (LLM knowledge)
2. Keyingi oy kutish
3. Paid tier ga o'tish

### Telegram Bot javob bermayapti

**Sabab:** Token noto'g'ri yoki bot admin emas

**Yechim:**
1. Token ni qayta tekshiring
2. Botni channel ga admin qilib qo'shing
3. `/start` qiling botda

---

## 📞 Yordam

- [OpenAI Documentation](https://platform.openai.com/docs)
- [Anthropic Documentation](https://docs.anthropic.com/)
- [Azure Bing Search Docs](https://learn.microsoft.com/en-us/bing/search-apis/)
- [Telegram Bot API](https://core.telegram.org/bots/api)

---

**Omad! Savollar bo'lsa yozing! 🚀**
