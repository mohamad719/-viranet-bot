import os
import hmac
from flask import Flask, request
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET")

if not TOKEN or not WEBHOOK_SECRET:
    raise RuntimeError("BOT_TOKEN or WEBHOOK_SECRET is missing")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)


@app.route("/")
def home():
    return "ViraNet Bot is running!"


@app.route("/webhook", methods=["POST"])
def webhook():
    received_secret = request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token", ""
    )

    if not hmac.compare_digest(received_secret, WEBHOOK_SECRET):
        return "Unauthorized", 403

    if request.is_json:
        update = telebot.types.Update.de_json(
            request.get_data().decode("utf-8")
        )
        bot.process_new_updates([update])
        return "OK", 200

    return "Invalid content type", 400


@app.route("/setup-webhook/<setup_key>")
def setup_webhook(setup_key):
    if not hmac.compare_digest(setup_key, WEBHOOK_SECRET):
        return "Unauthorized", 403

    base_url = os.environ.get("RENDER_EXTERNAL_URL")

    if not base_url:
        return "Render URL not found", 500

    result = bot.set_webhook(
        url=f"{base_url}/webhook",
        secret_token=WEBHOOK_SECRET
    )

    if result:
        return "ViraNet webhook connected successfully!"

    return "Webhook connection failed", 500


@bot.message_handler(commands=["start"])
def start(message):
    markup = telebot.types.ReplyKeyboardMarkup(
        resize_keyboard=True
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

    for button in buttons:
        markup.add(button)

    bot.send_message(
        message.chat.id,
        "🌐 به فروشگاه ViraNet خوش آمدید!",
        reply_markup=markup
    )


@bot.message_handler(func=lambda message: True)
def menu(message):
    bot.reply_to(
        message,
        "این بخش به‌زودی فعال می‌شود ❤️"
    )
