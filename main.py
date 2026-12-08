import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    text = (
        "🌐 به فروشگاه ViraNet خوش آمدید!\n\n"
        "برای استفاده از خدمات، یکی از گزینه‌ها را انتخاب کنید:"
    )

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
        text,
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: True)
def menu(message):
    bot.reply_to(
        message,
        "این بخش به‌زودی فعال می‌شود. ❤️"
    )

bot.infinity_polling()
