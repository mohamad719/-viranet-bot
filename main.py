import os
from flask import Flask, request
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route("/")
def home():
    return "ViraNet Bot is running!"

@app.route("/webhook/" + WEBHOOK_SECRET, methods=["POST"])
def webhook():
    if request.headers.get("content-type") == "application/json":
        json_string = request.get_data().decode("utf-8")
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return "OK", 200
    return "Invalid content type", 403

@bot.message_handler(commands=["start"])
def start(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)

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
    bot.reply_to(message, "این بخش به‌زودی فعال می‌شود ❤️")
