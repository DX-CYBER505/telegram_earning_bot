# Pochi Pochi Earning Bot

A multi-language Telegram earning bot with a web dashboard, allowing users to earn points by watching ads, completing tasks, and referring friends. Points can be swapped for USDT, with manual withdrawals approved by the admin. The project uses Python (backend), Java (ad server), and HTML/JavaScript (frontend).

## Features
- **Ad Viewing**: Earn points via Adsterra Popunder ads (30 ads/session, 90/day, 1-hour cooldown).
- **Tasks**: Daily check-in and follow @PochiPochiNews.
- **Referral System**: Earn points for referrals.
- **Leaderboard**: Top 10 users by points.
- **USDT Swap**: Convert points to USDT (0.0005 USDT/point).
- **Withdrawals**: Manual USDT withdrawals (Binance, OKX, Trust Wallet).
- **Admin Panel**: Manage settings and withdrawals.
- **Security**: CAPTCHA prevents bot abuse.
- **Web Dashboard**: View balance, stats, and leaderboard.
- **Dual-Language**: English and Bangla support.

## Project Structure
```
telegram_earning_bot/
├── backend/
│   ├── bot.py
│   └── requirements.txt
├── adserver/
│   ├── src/main/java/com/earningbot/AdServer.java
│   └── pom.xml
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── styles.css
├── README.md
└── .gitignore
```

## Prerequisites
- Python 3.8+
- Java 17+ (with Maven)
- MongoDB Atlas account
- Telegram bot token (@BotFather)
- Adsterra account with Popunder ad unit
- Node.js (optional for frontend development)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/telegram_earning_bot.git
cd telegram_earning_bot
```

### 2. Backend Setup (Python)
- Install dependencies:
  ```bash
  cd backend
  pip install -r requirements.txt
  ```
- Update `MONGO_URI`, `TOKEN`, and `AD_SERVER_URL` in `backend/bot.py`.
- Configure MongoDB Atlas:
  - Log in to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas).
  - Add your server IP or `0.0.0.0/0` in **Network Access**.
  - Ensure `botuser` and password match `MONGO_URI`.

### 3. Ad Server Setup (Java)
- Navigate to ad server directory:
  ```bash
  cd adserver
  ```
- Build and run with Maven:
  ```bash
  mvn clean install
  mvn spring-boot:run
  ```
- The server runs on `http://localhost:8080`. Update `AD_SERVER_URL` in `bot.py` if hosted elsewhere.

### 4. Frontend Setup
- Host `frontend` files using a simple HTTP server (e.g., Python’s `http.server`):
  ```bash
  cd frontend
  python -m http.server 8000
  ```
- Access at `http://localhost:8000`. Update `dashboard_url` in `bot.py` and `BACKEND_URL` in `script.js` after hosting.

### 5. Run the Bot
- Start the Python backend:
  ```bash
  cd backend
  python bot.py
  ```
- Test via Telegram with `/start`. Complete CAPTCHA and explore features.
- Access the web dashboard at `http://localhost:8000` with your Telegram user ID.

### 6. Hosting (Placeholder)
- Provide hosting details (e.g., Heroku, DigitalOcean) for deployment instructions.
- Example for Heroku:
  ```bash
  heroku create your-app-name
  heroku git:remote -a your-app-name
  git add .
  git commit -m "Initial commit"
  git push heroku main
  heroku config:set TOKEN=your_bot_token MONGO_URI=your_mongo_uri
  ```

## Security Notes
- Keep `TOKEN` and `MONGO_URI` in environment variables (`.env` file, not committed).
- Change MongoDB password after testing.
- Use HTTPS for frontend and ad server in production.

## Profit Strategy
- **Ad Revenue**: Adsterra Popunder ads yield ~$10-$50 per 1000 views.
- **Payouts**: 1000 ad views = 1000 points = 0.5 USDT, yielding ~$9.5-$49.5 profit.
- **Settings**: Adjust via admin panel (`/set` command in Telegram).

## Contributing
Fork the repository, submit issues, or create pull requests to enhance the bot.

## License
MIT License

---

# পোচি পোচি আর্নিং বট

একটি বহু-ভাষা টেলিগ্রাম বট এবং ওয়েব ড্যাশবোর্ড, যা ব্যবহারকারীদের বিজ্ঞাপন দেখে, টাস্ক সম্পন্ন করে এবং রেফারেলের মাধ্যমে পয়েন্ট উপার্জন করতে দেয়। পয়েন্ট USDT-এ রূপান্তর করা যায় এবং অ্যাডমিন ম্যানুয়ালি উত্তোলন অনুমোদন করে। প্রকল্পটি Python (ব্যাকএন্ড), Java (অ্যাড সার্ভার), এবং HTML/JavaScript (ফ্রন্টএন্ড) ব্যবহার করে।

## ফিচারসমূহ
- **বিজ্ঞাপন দেখা**: Adsterra পপআন্ডার বিজ্ঞাপন (প্রতি সেশনে ৩০টি, দৈনিক ৯০টি, ১ ঘন্টা কুলডাউন)।
- **টাস্কসমূহ**: দৈনিক চেক-ইন এবং @PochiPochiNews ফলো।
- **রেফারেল সিস্টেম**: রেফারেলের জন্য পয়েন্ট।
- **লিডারবোর্ড**: শীর্ষ ১০ ব্যবহারকারী।
- **USDT রূপান্তর**: ০.০০০৫ USDT/পয়েন্ট হারে।
- **উত্তোলন**: Binance, OKX, Trust Wallet এর মাধ্যমে ম্যানুয়াল উত্তোলন।
- **অ্যাডমিন প্যানেল**: সেটিংস এবং উত্তোলন পরিচালনা।
- **নিরাপত্তা**: CAPTCHA দিয়ে বট অপব্যবহার প্রতিরোধ।
- **ওয়েব ড্যাশবোর্ড**: ব্যালেন্স, পরিসংখ্যান, এবং লিডারবোর্ড দেখুন।
- **দ্বৈত-ভাষা**: ইংরেজি এবং বাংলা।

## প্রকল্প গঠন
```
telegram_earning_bot/
├── backend/
│   ├── bot.py
│   └── requirements.txt
├── adserver/
│   ├── src/main/java/com/earningbot/AdServer.java
│   └── pom.xml
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── styles.css
├── README.md
└── .gitignore
```

## প্রয়োজনীয়তা
- Python 3.8+
- Java 17+ (Maven সহ)
- MongoDB Atlas অ্যাকাউন্ট
- টেলিগ্রাম বট টোকেন (@BotFather)
- Adsterra অ্যাকাউন্ট এবং পপআন্ডার অ্যাড ইউনিট
- Node.js (ফ্রন্টএন্ড ডেভেলপমেন্টের জন্য ঐচ্ছিক)

## সেটআপ নির্দেশনা

### ১. রিপোজিটরি ক্লোন করুন
```bash
git clone https://github.com/your-username/telegram_earning_bot.git
cd telegram_earning_bot
```

### ২. ব্যাকএন্ড সেটআপ (Python)
- ডিপেন্ডেন্সি ইনস্টল করুন:
  ```bash
  cd backend
  pip install -r requirements.txt
  ```
- `backend/bot.py`-এ `MONGO_URI`, `TOKEN`, এবং `AD_SERVER_URL` আপডেট করুন।
- MongoDB Atlas কনফিগার করুন:
  - [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)-এ লগইন করুন।
  - **Network Access**-এ সার্ভার IP বা `0.0.0.0/0` যোগ করুন।
  - `MONGO_URI`-এর `botuser` এবং পাসওয়ার্ড মিলিয়ে নিন।

### ৩. অ্যাড সার্ভার সেটআপ (Java)
- অ্যাড সার্ভার ফোল্ডারে যান:
  ```bash
  cd adserver
  ```
- Maven দিয়ে বিল্ড এবং চালান:
  ```bash
  mvn clean install
  mvn spring-boot:run
  ```
- সার্ভার `http://localhost:8080`-এ চলে। হোস্টিংয়ের পর `bot.py`-এ `AD_SERVER_URL` আপডেট করুন।

### ৪. ফ্রন্টএন্ড সেটআপ
- `frontend` ফাইলগুলো সাধারণ HTTP সার্ভারে হোস্ট করুন:
  ```bash
  cd frontend
  python -m http.server 8000
  ```
- `http://localhost:8000`-এ ড্যাশবোর্ড দেখুন। হোস্টিংয়ের পর `bot.py`-এ `dashboard_url` এবং `script.js`-এ `BACKEND_URL` আপডেট করুন।

### ৫. বট চালান
- Python ব্যাকএন্ড শুরু করুন:
  ```bash
  cd backend
  python bot.py
  ```
- টেলিগ্রামে `/start` দিয়ে টেস্ট করুন। CAPTCHA সমাধান করুন এবং ফিচারগুলো পরীক্ষা করুন।
- ওয়েব ড্যাশবোর্ডে টেলিগ্রাম ইউজার আইডি দিয়ে লগইন করুন।

### ৬. হোস্টিং (প্লেসহোল্ডার)
- হোস্টিং বিবরণ (Heroku, DigitalOcean) প্রদান করুন।
- Heroku উদাহরণ:
  ```bash
  heroku create your-app-name
  heroku git:remote -a your-app-name
  git add .
  git commit -m "Initial commit"
  git push heroku main
  heroku config:set TOKEN=your_bot_token MONGO_URI=your_mongo_uri
  ```

## নিরাপত্তা নোট
- `TOKEN` এবং `MONGO_URI` এনভায়রনমেন্ট ভেরিয়েবলে রাখুন (`.env` ফাইল, কমিট করবেন না)।
- টেস্টিংয়ের পর MongoDB পাসওয়ার্ড পরিবর্তন করুন।
- প্রোডাকশনে ফ্রন্টএন্ড এবং অ্যাড সার্ভারের জন্য HTTPS ব্যবহার করুন।

## লাভের কৌশল
- **বিজ্ঞাপন আয়**: Adsterra পপআন্ডার বিজ্ঞাপন প্রতি ১০০০ ভিউতে ~$১০-$৫০।
- **পেআউট**: ১০০০ ভিউ = ১০০০ পয়েন্ট = ০.৫ USDT, ~$৯.৫-$৪৯.৫ লাভ।
- **সেটিংস**: টেলিগ্রামে `/set` কমান্ড দিয়ে সমন্বয় করুন।

## অবদান
রিপোজিটরি ফর্ক করুন, ইস্যু জমা দিন, বা পুল রিকোয়েস্ট তৈরি করুন।

## লাইসেন্স
MIT লাইসেন্স