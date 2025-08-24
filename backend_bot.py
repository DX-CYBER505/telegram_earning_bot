import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from pymongo import MongoClient
import datetime
import random
import requests
import json

# Bot Token
TOKEN = '7771736139:AAFhBdAAZF6-rV7YCX08hHK_FAYrHDe8sL0'
bot = telebot.TeleBot(TOKEN)

# Admin user ID
ADMIN_ID = 6277866627

# MongoDB setup
MONGO_URI = 'mongodb+srv://botuser:Xyz12345@tgbot.wh52pfi.mongodb.net/?retryWrites=true&w=majority&appName=tgbot'
client = MongoClient(MONGO_URI)
db = client['earning_bot']
users_collection = db['users']
settings_collection = db['settings']
withdraw_requests_collection = db['withdraw_requests']

# Adsterra API Token and Java Ad Server URL
ADSTERRA_API_TOKEN = '0bc23fcccc35acd927d3e508222416b9'
AD_SERVER_URL = 'http://localhost:8080/ad'  # Update with Java server URL after hosting

# Language dictionaries
languages = {
    'en': {
        'choose_language': 'Welcome to Pochi Pochi Earning Bot! Choose your language:',
        'menu': '🏠 Main Menu',
        'balance': '💰 Balance',
        'earn_ads': '📺 Earn from Ads',
        'tasks': '📋 Tasks',
        'referral': '🤝 Referral',
        'leaderboard': '🏆 Leaderboard',
        'swap': '🔄 Swap Points to USDT',
        'withdraw': '💸 Withdraw USDT',
        'admin': '🔧 Admin Panel',
        'back': '⬅ Back to Menu',
        'stats': '📊 Your Stats',
        'captcha_prompt': 'Please solve this CAPTCHA: {num1} + {num2} = ? Send the answer.',
        'captcha_success': 'CAPTCHA verified! Access granted.',
        'captcha_fail': 'Wrong answer. Try again.',
        'balance_info': '💰 Points: {points}\n💸 USDT: {usdt}\nView dashboard: {dashboard}',
        'stats_info': '📊 Stats:\nAds Watched: {ads}\nReferrals: {referrals}\nTotal Points: {total_points}',
        'ads_instruction': 'Click "Watch Ad" to earn points.\nLimits: 30 ads/session, 1h cooldown, max 90 ads/day.',
        'watch_ad': 'Watch Ad',
        'ad_watched': 'Ad watched! Earned {points} points.',
        'session_limit': 'Session limit reached. Cooldown: {time} minutes.',
        'daily_limit': 'Daily ad limit reached. Try again tomorrow.',
        'referral_link': 'Referral link: {link}\nReferrals: {referrals}\nPoints: {points}',
        'leaderboard_title': '🏆 Leaderboard (Top 10):',
        'no_leaderboard': 'No users on leaderboard yet.',
        'swap_instruction': 'Send /swap <points> to convert to USDT (Rate: 1 point = {rate} USDT).',
        'swap_success': 'Swapped {points} points to {usdt} USDT. Balance: {balance}',
        'swap_fail': 'Not enough points or invalid amount.',
        'withdraw_instruction': 'Send /withdraw <amount> <method> <wallet_address>\nMethods: binance, okx, trust\nMin: {min} USDT',
        'withdraw_success': 'Withdrawal request for {amount} USDT via {method} to {wallet} sent. Await admin approval.',
        'withdraw_fail': 'Error: Insufficient USDT, below min ({min}), invalid method, or invalid request.',
        'task_daily': 'Daily Check-in',
        'claim_daily': 'Claim Daily Points',
        'daily_claimed': 'Daily points claimed! Earned {points} points.',
        'daily_already': 'You already claimed today.',
        'task_follow': 'Follow Social Media',
        'claim_follow': 'Claim Follow Reward',
        'follow_instruction': 'Follow our channel: {link}\nThen click "Claim Follow Reward".',
        'follow_claimed': 'Follow reward claimed! Earned {points} points.',
        'follow_already': 'You already claimed this reward.',
        'admin_settings': '🔧 Admin Panel\n/set <key> <value> to change settings.\nCurrent:\n{settings}',
        'admin_requests': 'Pending Withdrawals:\n{requests}',
        'admin_analytics': '📈 Analytics:\nUsers: {users}\nAds Watched: {ads}\nWithdrawals: {withdrawals} USDT',
        'approve_withdraw': '✅ Approve {id}',
        'deny_withdraw': '❌ Deny {id}',
        'setting_updated': 'Setting {key} updated to {value}.',
        'withdraw_approved': 'Withdrawal {id} approved.',
        'withdraw_denied': 'Withdrawal {id} denied.',
        'ad_error': 'Error loading ad. Try again later.'
    },
    'bn': {
        'choose_language': 'পোচি পোচি আর্নিং বটে স্বাগতম! আপনার ভাষা নির্বাচন করুন:',
        'menu': '🏠 প্রধান মেনু',
        'balance': '💰 ব্যালেন্স',
        'earn_ads': '📺 বিজ্ঞাপন থেকে উপার্জন',
        'tasks': '📋 টাস্কসমূহ',
        'referral': '🤝 রেফারেল',
        'leaderboard': '🏆 লিডারবোর্ড',
        'swap': '🔄 পয়েন্ট USDT-এ রূপান্তর',
        'withdraw': '💸 USDT উত্তোলন',
        'admin': '🔧 অ্যাডমিন প্যানেল',
        'back': '⬅ মেনুতে ফিরে যান',
        'stats': '📊 আপনার পরিসংখ্যান',
        'captcha_prompt': 'এই CAPTCHA সমাধান করুন: {num1} + {num2} = ? উত্তর পাঠান।',
        'captcha_success': 'CAPTCHA যাচাই হয়েছে! প্রবেশ অনুমোদিত।',
        'captcha_fail': 'ভুল উত্তর। আবার চেষ্টা করুন।',
        'balance_info': '💰 পয়েন্ট: {points}\n💸 USDT: {usdt}\nড্যাশবোর্ড দেখুন: {dashboard}',
        'stats_info': '📊 পরিসংখ্যান:\nবিজ্ঞাপন দেখা: {ads}\nরেফারেল: {referrals}\nমোট পয়েন্ট: {total_points}',
        'ads_instruction': '"বিজ্ঞাপন দেখুন" ক্লিক করুন।\nসীমা: প্রতি সেশনে ৩০টি, ১ঘন্টা কুলডাউন, দৈনিক ৯০টি।',
        'watch_ad': 'বিজ্ঞাপন দেখুন',
        'ad_watched': 'বিজ্ঞাপন দেখা হয়েছে! {points} পয়েন্ট উপার্জন।',
        'session_limit': 'সেশন সীমা পৌঁছেছে। কুলডাউন: {time} মিনিট।',
        'daily_limit': 'দৈনিক সীমা পৌঁছেছে। আগামীকাল চেষ্টা করুন।',
        'referral_link': 'রেফারেল লিঙ্ক: {link}\nরেফারেল: {referrals}\nপয়েন্ট: {points}',
        'leaderboard_title': '🏆 লিডারবোর্ড (শীর্ষ ১০):',
        'no_leaderboard': 'লিডারবোর্ডে কোনো ব্যবহারকারী নেই।',
        'swap_instruction': '/swap <points> পাঠান USDT-এ রূপান্তর করতে (রেট: ১ পয়েন্ট = {rate} USDT)।',
        'swap_success': '{points} পয়েন্ট {usdt} USDT-এ রূপান্তরিত। ব্যালেন্স: {balance}',
        'swap_fail': 'পর্যাপ্ত পয়েন্ট নেই বা অবৈধ পরিমাণ।',
        'withdraw_instruction': '/withdraw <amount> <method> <wallet_address> পাঠান।\nমেথড: binance, okx, trust\nন্যূনতম: {min} USDT',
        'withdraw_success': '{amount} USDT {method} এর মাধ্যমে {wallet}-এ উত্তোলন অনুরোধ পাঠানো হয়েছে।',
        'withdraw_fail': 'ত্রুটি: অপর্যাপ্ত USDT, ন্যূনতম ({min}) এর নিচে, অবৈধ মেথড।',
        'task_daily': 'দৈনিক চেক-ইন',
        'claim_daily': 'দৈনিক পয়েন্ট দাবি',
        'daily_claimed': 'দৈনিক পয়েন্ট দাবি! {points} পয়েন্ট উপার্জন।',
        'daily_already': 'আপনি আজকের দাবি করে ফেলেছেন।',
        'task_follow': 'সোশ্যাল মিডিয়া ফলো',
        'claim_follow': 'ফলো পুরস্কার দাবি',
        'follow_instruction': 'আমাদের চ্যানেল ফলো করুন: {link}\nতারপর "ফলো পুরস্কার দাবি" ক্লিক করুন।',
        'follow_claimed': 'ফলো পুরস্কার দাবি! {points} পয়েন্ট উপার্জন।',
        'follow_already': 'আপনি এই পুরস্কার দাবি করেছেন।',
        'admin_settings': '🔧 অ্যাডমিন প্যানেল\n/set <key> <value> সেটিংস পরিবর্তন।\nবর্তমান:\n{settings}',
        'admin_requests': 'পেন্ডিং উত্তোলন:\n{requests}',
        'admin_analytics': '📈 পরিসংখ্যান:\nব্যবহারকারী: {users}\nবিজ্ঞাপন দেখা: {ads}\nউত্তোলন: {withdrawals} USDT',
        'approve_withdraw': '✅ অনুমোদন {id}',
        'deny_withdraw': '❌ প্রত্যাখ্যান {id}',
        'setting_updated': 'সেটিং {key} {value}-এ আপডেট।',
        'withdraw_approved': 'উত্তোলন {id} অনুমোদিত।',
        'withdraw_denied': 'উত্তোলন {id} প্রত্যাখ্যাত।',
        'ad_error': 'বিজ্ঞাপন লোড ত্রুটি। পরে চেষ্টা করুন।'
    }
}

# Default settings
default_settings = {
    'points_per_ad': 1.0,
    'points_per_referral': 10.0,
    'points_daily_task': 5.0,
    'points_follow_task': 20.0,
    'ads_per_session': 30,
    'cooldown_seconds': 3600,
    'daily_ads_limit': 90,
    'usdt_rate': 0.0005,
    'min_withdraw': 1.0,
    'social_link': 'https://t.me/PochiPochiNews',
    'dashboard_url': 'http://localhost:8000'  # Update with frontend URL after hosting
}
for key, value in default_settings.items():
    if not settings_collection.find_one({'key': key}):
        settings_collection.insert_one({'key': key, 'value': value})

# Allowed payment methods
ALLOWED_METHODS = ['binance', 'okx', 'trust']

# Helper functions
def get_setting(key):
    setting = settings_collection.find_one({'key': key})
    return setting['value'] if setting else default_settings.get(key, 0)

def update_setting(key, value):
    settings_collection.update_one({'key': key}, {'$set': {'value': value}}, upsert=True)

def get_user_lang(user_id):
    user = users_collection.find_one({'user_id': user_id})
    return user['language'] if user else 'en'

def update_user_lang(user_id, lang):
    users_collection.update_one({'user_id': user_id}, {'$set': {'language': lang}}, upsert=True)

def register_user(user_id, username, referred_by=None):
    if not users_collection.find_one({'user_id': user_id}):
        users_collection.insert_one({
            'user_id': user_id,
            'username': username,
            'language': 'en',
            'points': 0.0,
            'usdt_balance': 0.0,
            'referred_by': referred_by,
            'referrals': 0,
            'last_ad_time': None,
            'ads_today': 0,
            'session_ads': 0,
            'total_ads': 0,
            'total_points': 0.0,
            'last_daily_claim': None,
            'follow_claimed': 0,
            'captcha_num': random.randint(1, 10),
            'captcha_answer': random.randint(1, 10),
            'captcha_attempts': 0
        })
    if referred_by and referred_by != user_id:
        users_collection.update_one({'user_id': referred_by}, {'$inc': {'referrals': 1, 'points': get_setting('points_per_referral'), 'total_points': get_setting('points_per_referral')}})

def can_watch_ad(user_id):
    now = datetime.datetime.now()
    user = users_collection.find_one({'user_id': user_id})
    last_ad_time = user.get('last_ad_time')
    ads_today = user.get('ads_today', 0)
    session_ads = user.get('session_ads', 0)

    if last_ad_time:
        last_ad = datetime.datetime.fromisoformat(last_ad_time)
        if last_ad.date() < now.date():
            users_collection.update_one({'user_id': user_id}, {'$set': {'ads_today': 0, 'session_ads': 0, 'last_ad_time': now.isoformat()}})
            ads_today = 0
            session_ads = 0

    daily_limit = int(get_setting('daily_ads_limit'))
    if ads_today >= daily_limit:
        return False, 'daily'

    ads_per_session = int(get_setting('ads_per_session'))
    if session_ads >= ads_per_session:
        cooldown = int(get_setting('cooldown_seconds'))
        if (now - last_ad).total_seconds() >= cooldown:
            users_collection.update_one({'user_id': user_id}, {'$set': {'session_ads': 0}})
            return True, None
        else:
            remaining = cooldown - (now - last_ad).total_seconds()
            return False, remaining / 60
    return True, None

def verify_captcha(user_id, answer):
    user = users_collection.find_one({'user_id': user_id})
    attempts = user.get('captcha_attempts', 0)
    if attempts >= 3:
        users_collection.update_one({'user_id': user_id}, {'$set': {
            'captcha_attempts': 0,
            'captcha_num': random.randint(1, 10),
            'captcha_answer': random.randint(1, 10)
        }})
        return False, True
    if int(answer) == user['captcha_answer']:
        users_collection.update_one({'user_id': user_id}, {'$set': {'captcha_attempts': 0}})
        return True, False
    users_collection.update_one({'user_id': user_id}, {'$inc': {'captcha_attempts': 1}})
    return False, False

def send_main_menu(user_id, lang, message_id=None):
    texts = languages[lang]
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(InlineKeyboardButton(texts['balance'], callback_data='balance'))
    markup.add(InlineKeyboardButton(texts['stats'], callback_data='stats'))
    markup.add(InlineKeyboardButton(texts['earn_ads'], callback_data='earn_ads'))
    markup.add(InlineKeyboardButton(texts['tasks'], callback_data='tasks'))
    markup.add(InlineKeyboardButton(texts['referral'], callback_data='referral'))
    markup.add(InlineKeyboardButton(texts['leaderboard'], callback_data='leaderboard'))
    markup.add(InlineKeyboardButton(texts['swap'], callback_data='swap'))
    markup.add(InlineKeyboardButton(texts['withdraw'], callback_data='withdraw'))
    if user_id == ADMIN_ID:
        markup.add(InlineKeyboardButton(texts['admin'], callback_data='admin'))
    if message_id:
        bot.edit_message_text(texts['menu'], user_id, message_id, reply_markup=markup)
    else:
        bot.send_message(user_id, texts['menu'], reply_markup=markup)

# Handlers
@bot.message_handler(commands=['start'])
def start_handler(message):
    user_id = message.chat.id
    username = message.from_user.username or f'user_{user_id}'
    args = message.text.split()
    referred_by = int(args[1]) if len(args) > 1 else None
    register_user(user_id, username, referred_by)
    lang = get_user_lang(user_id)
    user = users_collection.find_one({'user_id': user_id})
    num1, answer = user['captcha_num'], user['captcha_answer']
    num2 = answer - num1
    bot.send_message(user_id, languages['en']['captcha_prompt'].format(num1=num1, num2=num2))
    bot.register_next_step_handler(message, lambda msg: captcha_handler(msg, referred_by))

def captcha_handler(message, referred_by):
    user_id = message.chat.id
    lang = get_user_lang(user_id)
    texts = languages[lang]
    try:
        success, reset = verify_captcha(user_id, message.text)
        if success:
            bot.send_message(user_id, texts['captcha_success'])
            send_main_menu(user_id, lang)
        elif reset:
            user = users_collection.find_one({'user_id': user_id})
            num1, answer = user['captcha_num'], user['captcha_answer']
            num2 = answer - num1
            bot.send_message(user_id, texts['captcha_fail'] + '\n' + texts['captcha_prompt'].format(num1=num1, num2=num2))
            bot.register_next_step_handler(message, lambda msg: captcha_handler(msg, referred_by))
        else:
            bot.send_message(user_id, texts['captcha_fail'])
            bot.register_next_step_handler(message, lambda msg: captcha_handler(msg, referred_by))
    except:
        bot.send_message(user_id, texts['captcha_fail'])
        bot.register_next_step_handler(message, lambda msg: captcha_handler(msg, referred_by))

@bot.callback_query_handler(func=lambda call: call.data.startswith('set_lang_'))
def set_lang_handler(call):
    user_id = call.message.chat.id
    lang = call.data.split('_')[2]
    update_user_lang(user_id, lang)
    bot.delete_message(user_id, call.message.message_id)
    send_main_menu(user_id, lang)

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    user_id = call.message.chat.id
    lang = get_user_lang(user_id)
    texts = languages[lang]
    data = call.data

    if data == 'balance':
        user = users_collection.find_one({'user_id': user_id})
        dashboard_url = get_setting('dashboard_url')
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        bot.edit_message_text(texts['balance_info'].format(points=user['points'], usdt=user['usdt_balance'], dashboard=dashboard_url),
                              user_id, call.message.message_id, reply_markup=markup)

    elif data == 'stats':
        user = users_collection.find_one({'user_id': user_id})
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        bot.edit_message_text(texts['stats_info'].format(ads=user['total_ads'], referrals=user['referrals'], total_points=user['total_points']),
                              user_id, call.message.message_id, reply_markup=markup)

    elif data == 'earn_ads':
        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(InlineKeyboardButton(texts['watch_ad'], callback_data='watch_ad'))
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        bot.edit_message_text(texts['ads_instruction'], user_id, call.message.message_id, reply_markup=markup)

    elif data == 'watch_ad':
        can, info = can_watch_ad(user_id)
        if can:
            points = float(get_setting('points_per_ad'))
            now = datetime.datetime.now()
            try:
                response = requests.get(f"{AD_SERVER_URL}?user_id={user_id}", headers={'Authorization': f'Bearer {ADSTERRA_API_TOKEN}'})
                if response.status_code == 200:
                    ad_data = response.json()
                    ad_url = ad_data.get('ad_url', 'http://pl26780328.profitableratecpm.com/2e/7b/58/2e7b58d34093cfaae6a3392a1b1d6043')
                    markup = InlineKeyboardMarkup()
                    markup.add(InlineKeyboardButton("View Ad", url=ad_url))
                    bot.send_message(user_id, "Click to watch the ad:", reply_markup=markup)
                    users_collection.update_one({'user_id': user_id}, {'$inc': {
                        'points': points,
                        'total_points': points,
                        'ads_today': 1,
                        'session_ads': 1,
                        'total_ads': 1
                    }, '$set': {'last_ad_time': now.isoformat()}})
                    bot.answer_callback_query(call.id, texts['ad_watched'].format(points=points))
                else:
                    bot.answer_callback_query(call.id, texts['ad_error'], show_alert=True)
            except:
                bot.answer_callback_query(call.id, texts['ad_error'], show_alert=True)
        else:
            if info == 'daily':
                bot.answer_callback_query(call.id, texts['daily_limit'], show_alert=True)
            else:
                bot.answer_callback_query(call.id, texts['session_limit'].format(time=round(info)), show_alert=True)

    elif data == 'tasks':
        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(InlineKeyboardButton(texts['claim_daily'], callback_data='claim_daily'))
        markup.add(InlineKeyboardButton(texts['claim_follow'], callback_data='claim_follow'))
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        bot.edit_message_text(texts['tasks'], user_id, call.message.message_id, reply_markup=markup)

    elif data == 'claim_daily':
        now = datetime.datetime.now()
        user = users_collection.find_one({'user_id': user_id})
        last_claim = user.get('last_daily_claim')
        last_claim = datetime.datetime.fromisoformat(last_claim) if last_claim else None
        if last_claim is None or last_claim.date() < now.date():
            points = float(get_setting('points_daily_task'))
            users_collection.update_one({'user_id': user_id}, {'$inc': {'points': points, 'total_points': points}, '$set': {'last_daily_claim': now.isoformat()}})
            bot.answer_callback_query(call.id, texts['daily_claimed'].format(points=points))
        else:
            bot.answer_callback_query(call.id, texts['daily_already'], show_alert=True)

    elif data == 'claim_follow':
        user = users_collection.find_one({'user_id': user_id})
        if user['follow_claimed']:
            bot.answer_callback_query(call.id, texts['follow_already'], show_alert=True)
        else:
            link = get_setting('social_link')
            markup = InlineKeyboardMarkup()
            markup.add(InlineKeyboardButton("Follow Now", url=link))
            markup.add(InlineKeyboardButton(texts['claim_follow'], callback_data='confirm_follow'))
            markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
            bot.edit_message_text(texts['follow_instruction'].format(link=link), user_id, call.message.message_id, reply_markup=markup)

    elif data == 'confirm_follow':
        user = users_collection.find_one({'user_id': user_id})
        if not user['follow_claimed']:
            points = float(get_setting('points_follow_task'))
            users_collection.update_one({'user_id': user_id}, {'$inc': {'points': points, 'total_points': points}, '$set': {'follow_claimed': 1}})
            bot.answer_callback_query(call.id, texts['follow_claimed'].format(points=points))
            callback_handler(call)
        else:
            bot.answer_callback_query(call.id, texts['follow_already'], show_alert=True)

    elif data == 'referral':
        ref_link = f"https://t.me/{bot.get_me().username}?start={user_id}"
        user = users_collection.find_one({'user_id': user_id})
        points_from_ref = user['referrals'] * float(get_setting('points_per_referral'))
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        bot.edit_message_text(texts['referral_link'].format(link=ref_link, referrals=user['referrals'], points=points_from_ref),
                              user_id, call.message.message_id, reply_markup=markup)

    elif data == 'leaderboard':
        users = users_collection.find().sort('points', -1).limit(10)
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        if users.count():
            lb = '\n'.join(f"{i+1}. {user['username']} - {user['points']} points" for i, user in enumerate(users))
            bot.edit_message_text(texts['leaderboard_title'] + '\n' + lb, user_id, call.message.message_id, reply_markup=markup)
        else:
            bot.edit_message_text(texts['no_leaderboard'], user_id, call.message.message_id, reply_markup=markup)

    elif data == 'swap':
        rate = float(get_setting('usdt_rate'))
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        bot.edit_message_text(texts['swap_instruction'].format(rate=rate), user_id, call.message.message_id, reply_markup=markup)

    elif data == 'withdraw':
        min_w = float(get_setting('min_withdraw'))
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        bot.edit_message_text(texts['withdraw_instruction'].format(min=min_w), user_id, call.message.message_id, reply_markup=markup)

    elif data == 'admin':
        if user_id != ADMIN_ID:
            return
        settings_str = '\n'.join(f"{k}: {get_setting(k)}" for k in default_settings)
        requests = withdraw_requests_collection.find({'status': 'pending'})
        requests_str = '\n'.join(f"ID: {r['_id']}, User: {r['user_id']}, Amount: {r['amount']}, Method: {r['method']}, Wallet: {r['wallet']}, Time: {r['request_time']}" for r in requests) or 'None'
        total_users = users_collection.count_documents({})
        total_ads = users_collection.aggregate([{'$group': {'_id': None, 'total': {'$sum': '$total_ads'}}}]).next().get('total', 0)
        total_withdrawals = withdraw_requests_collection.aggregate([{'$match': {'status': 'approved'}}, {'$group': {'_id': None, 'total': {'$sum': '$amount'}}}]).next().get('total', 0) if withdraw_requests_collection.count_documents({'status': 'approved'}) else 0
        markup = InlineKeyboardMarkup(row_width=2)
        for r in withdraw_requests_collection.find({'status': 'pending'}):
            markup.add(InlineKeyboardButton(texts['approve_withdraw'].format(id=r['_id']), callback_data=f'approve_{r["_id"]}'))
            markup.add(InlineKeyboardButton(texts['deny_withdraw'].format(id=r['_id']), callback_data=f'deny_{r["_id"]}'))
        markup.add(InlineKeyboardButton(texts['back'], callback_data='back_menu'))
        bot.edit_message_text(
            texts['admin_settings'].format(settings=settings_str) + '\n\n' +
            texts['admin_requests'].format(requests=requests_str) + '\n\n' +
            texts['admin_analytics'].format(users=total_users, ads=total_ads, withdrawals=total_withdrawals),
            user_id, call.message.message_id, reply_markup=markup)

    elif data.startswith('approve_'):
        if user_id != ADMIN_ID:
            return
        req_id = data.split('_')[1]
        withdraw_requests_collection.update_one({'_id': req_id}, {'$set': {'status': 'approved'}})
        bot.answer_callback_query(call.id, texts['withdraw_approved'].format(id=req_id))
        callback_handler(call)

    elif data.startswith('deny_'):
        if user_id != ADMIN_ID:
            return
        req_id = data.split('_')[1]
        req = withdraw_requests_collection.find_one({'_id': req_id})
        users_collection.update_one({'user_id': req['user_id']}, {'$inc': {'usdt_balance': req['amount']}})
        withdraw_requests_collection.update_one({'_id': req_id}, {'$set': {'status': 'denied'}})
        bot.answer_callback_query(call.id, texts['withdraw_denied'].format(id=req_id))
        callback_handler(call)

    elif data == 'back_menu':
        send_main_menu(user_id, lang, call.message.message_id)

@bot.message_handler(commands=['swap'])
def swap_handler(message):
    user_id = message.chat.id
    lang = get_user_lang(user_id)
    texts = languages[lang]
    try:
        points = float(message.text.split()[1])
        user = users_collection.find_one({'user_id': user_id})
        if points > user['points'] or points <= 0:
            bot.reply_to(message, texts['swap_fail'])
            return
        rate = float(get_setting('usdt_rate'))
        usdt = points * rate
        users_collection.update_one({'user_id': user_id}, {'$inc': {'points': -points, 'usdt_balance': usdt}})
        user = users_collection.find_one({'user_id': user_id})
        bot.reply_to(message, texts['swap_success'].format(points=points, usdt=usdt, balance=user['usdt_balance']))
    except:
        bot.reply_to(message, texts['swap_fail'])

@bot.message_handler(commands=['withdraw'])
def withdraw_handler(message):
    user_id = message.chat.id
    lang = get_user_lang(user_id)
    texts = languages[lang]
    try:
        args = message.text.split()[1:]
        amount = float(args[0])
        method = args[1].lower()
        wallet = args[2]
        if method not in ALLOWED_METHODS:
            bot.reply_to(message, texts['withdraw_fail'].format(min=get_setting('min_withdraw')))
            return
        min_w = float(get_setting('min_withdraw'))
        user = users_collection.find_one({'user_id': user_id})
        if amount > user['usdt_balance'] or amount < min_w or amount <= 0:
            bot.reply_to(message, texts['withdraw_fail'].format(min=min_w))
            return
        now = datetime.datetime.now().isoformat()
        withdraw_requests_collection.insert_one({
            '_id': str(withdraw_requests_collection.count_documents({}) + 1),
            'user_id': user_id,
            'amount': amount,
            'method': method,
            'wallet': wallet,
            'status': 'pending',
            'request_time': now
        })
        users_collection.update_one({'user_id': user_id}, {'$inc': {'usdt_balance': -amount}})
        bot.reply_to(message, texts['withdraw_success'].format(amount=amount, method=method, wallet=wallet))
        bot.send_message(ADMIN_ID, f"New withdraw request: User {user_id}, Amount {amount}, Method {method}, Wallet {wallet}, Time: {now}")
    except:
        bot.reply_to(message, texts['withdraw_fail'].format(min=get_setting('min_withdraw')))

@bot.message_handler(commands=['set'])
def set_handler(message):
    user_id = message.chat.id
    if user_id != ADMIN_ID:
        return
    lang = get_user_lang(user_id)
    texts = languages[lang]
    try:
        args = message.text.split()[1:]
        key = args[0]
        value = ' '.join(args[1:])
        if key in default_settings:
            update_setting(key, value)
            bot.reply_to(message, texts['setting_updated'].format(key=key, value=value))
        else:
            bot.reply_to(message, f"Invalid key. Available: {', '.join(default_settings.keys())}")
    except:
        bot.reply_to(message, 'Invalid /set command. Usage: /set <key> <value>')

# Start the bot
bot.infinity_polling()