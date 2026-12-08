import os
import hmac
import logging
from flask import Flask, request
import telebot
# تنظیم گزارش‌ها
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)
logger = logging.getLogger(__name__)
# دریافت تنظیمات Render
TOKEN = os.environ.get("BOT_TOKEN")
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET")
if not TOKEN or not WEBHOOK_SECRET:
    raise RuntimeError("BOT_TOKEN or WEBHOOK_SECRET is missing")
# ساخت ربات
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)
# صفحه اصلی
@app.route("/")
def home():
    return "ViraNet Bot is running!"
# دریافت پیام‌های تلگرام
@app.route("/webhook", methods=["POST"])
def webhook():
    received_secret = request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token", ""
    )
    if not hmac.compare_digest(received_secret, WEBHOOK_SECRET):
        logger.warning("WEBHOOK SECRET IS INVALID")
        return "Unauthorized", 403
    if not request.is_json:
        logger.warning("INVALID CONTENT TYPE")
        return "Invalid content type", 400
    try:
        update_data = request.get_json()
        logger.info("TELEGRAM UPDATE RECEIVED: %s", update_data)
        update = telebot.types.Update.de_json(update_data)
        bot.process_new_updates([update])
        logger.info("TELEGRAM UPDATE PROCESSED")
        return "OK", 200
    except Exception:
        logger.exception("WEBHOOK PROCESSING ERROR")
        return "Internal Server Error", 500
# اتصال وب‌هوک
@app.route("/setup-webhook/<setup_key>")
def setup_webhook(setup_key):
    if not hmac.compare_digest(setup_key, WEBHOOK_SECRET):
        return "Unauthorized", 403
    base_url = os.environ.get("RENDER_EXTERNAL_URL")
    if not base_url:
        return "Render URL not found", 500
    try:
        result = bot.set_webhook(
            url=f"{base_url}/webhook",
            secret_token=WEBHOOK_SECRET
        )
        if result:
            logger.info("WEBHOOK CONNECTED SUCCESSFULLY")
            return "ViraNet webhook connected successfully!"
        return "Webhook connection failed", 500
    except Exception:
        logger.exception("WEBHOOK SETUP ERROR")
        return "Webhook setup error", 500
# منوی اصلی
def main_menu():
    markup = telebot.types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        row_width=2
    )
    buttons = [
        "🛒 خرید اشتراک",
        "💰 تعرفه‌ها",
        "🎁 تست رایگان",
        "📦 سرویس‌های من",
        "🔄 تمدید اشتراک",
        "👥 دعوت دوستان",
        "🏆 جوایز من",
        "🎧 پشتیبانی",
        "📞 تماس با مدیریت"
    ]
    markup.add(*buttons)
    return markup
# دستور شروع
@bot.message_handler(commands=["start"])
def start(message):
    logger.info("START HANDLER EXECUTED")
    try:
        bot.send_message(
            message.chat.id,
            "🌐 به فروشگاه ViraNet خوش آمدید!\n\n"
            "برای استفاده از خدمات، یکی از گزینه‌های زیر را انتخاب کنید:",
            reply_markup=main_menu()
        )
        logger.info("WELCOME MESSAGE SENT")
    except Exception:
        logger.exception("START MESSAGE ERROR")
# خرید اشتراک
@bot.message_handler(func=lambda m: m.text == "🛒 خرید اشتراک")
def buy(message):
    bot.send_message(
        message.chat.id,
        "🛒 بخش خرید اشتراک ViraNet\n\n"
        "برای خرید سرویس VPN، با پشتیبانی ارتباط بگیرید."
    )
# تعرفه‌ها
@bot.message_handler(func=lambda m: m.text == "💰 تعرفه‌ها")
def prices(message):
    bot.send_message(
        message.chat.id,
        "💰 تعرفه‌های ViraNet\n\n"
        "قیمت پلن‌ها به‌زودی اعلام می‌شود."
    )
# تست رایگان
@bot.message_handler(func=lambda m: m.text == "🎁 تست رایگان")
def free_test(message):
    bot.send_message(
        message.chat.id,
        "🎁 درخواست تست رایگان\n\n"
        "برای دریافت تست رایگان با پشتیبانی ارتباط بگیرید."
    )
# سرویس‌های من
@bot.message_handler(func=lambda m: m.text == "📦 سرویس‌های من")
def my_services(message):
    bot.send_message(
        message.chat.id,
        "📦 سرویس‌های شما\n\n"
        "هنوز سرویسی در حساب شما ثبت نشده است."
    )
# تمدید اشتراک
@bot.message_handler(func=lambda m: m.text == "🔄 تمدید اشتراک")
def renew(message):
    bot.send_message(
        message.chat.id,
        "🔄 تمدید اشتراک\n\n"
        "برای تمدید سرویس خود با پشتیبانی ارتباط بگیرید."
    )
# دعوت دوستان
@bot.message_handler(func=lambda m: m.text == "👥 دعوت دوستان")
def invite(message):
    bot.send_message(
        message.chat.id,
        "👥 دعوت دوستان\n\n"
        "سیستم دعوت دوستان به‌زودی فعال می‌شود."
    )
# جوایز
@bot.message_handler(func=lambda m: m.text == "🏆 جوایز من")
def rewards(message):
    bot.send_message(
        message.chat.id,
        "🏆 جوایز ViraNet\n\n"
        "بخش جوایز به‌زودی فعال می‌شود."
    )
# پشتیبانی
@bot.message_handler(func=lambda m: m.text == "🎧 پشتیبانی")
def support(message):
    bot.send_message(
        message.chat.id,
        "🎧 پشتیبانی ViraNet\n\n"
        "برای دریافت راهنمایی با مدیریت فروشگاه تماس بگیرید."
    )
# تماس با مدیریت
@bot.message_handler(func=lambda m: m.text == "📞 تماس با مدیریت")
def contact(message):
    bot.send_message(
        message.chat.id,
        "📞 برای ارتباط با مدیریت ViraNet، "
        "پیام خود را همین‌جا ارسال کنید."
    )
# پیام‌های ناشناخته
@bot.message_handler(func=lambda m: True)
def unknown(message):
    bot.send_message(
        message.chat.id,
        "لطفاً یکی از دکمه‌های منوی اصلی را انتخاب کنید ❤️",
        reply_markup=main_menu()
    )
