import os
import telebot

TOKEN = os.environ["BOT_TOKEN"]
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Assalomu alaykum! 🥊 BOKS APPARAT do‘koniga xush kelibsiz!",
        reply_markup=main_menu()
    )

def main_menu():
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("🥊 Boks apparatlari", "💰 Narxlar")
    markup.row("🔧 Ehtiyot qismlar", "🛡 Kafolat")
    markup.row("🚚 Yetkazib berish", "📝 Buyurtma berish")
    return markup

bot.infinity_polling()
