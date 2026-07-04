from telebot import TeleBot
from telebot.types import Message

TOKEN = "8821884030:AAGlHuN_D7lG48v9FTbgEpcinD3ExAodD-U"
GROUP_ID = -1002446130211

bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message: Message):
    bot.reply_to(message, f"Assalomu alaykum {message.from_user.full_name}!")


@bot.message_handler(commands=['help'])
def help_cmd(message: Message):
    bot.reply_to(message, "Buyruqlar:\n/start\n/help\n/about\n/id\n/send_group rekmlama matni")

@bot.message_handler(commands=['about'])
def about(message: Message):
    bot.reply_to(message, "@nigoxim bot egasi")

@bot.message_handler(commands=['id'])
def get_id(message: Message):
    bot.reply_to(message, f"Sizning ID: <code>{message.chat.id}</code>", parse_mode = 'HTML')

@bot.message_handler(commands=['send_group'])
def send_group(message: Message):
    text = message.text.replace("/send_group", "").strip()

    if text == "":
        bot.reply_to(message, "Matn kiriting.\n\nNamuna: /send_group <code>reklama matn</code>", parse_mode = 'html')
        return

    bot.send_message(GROUP_ID, text)
    bot.reply_to(message, "Guruhga yuborildi.")


@bot.message_handler(content_types=['text', 'photo', 'sticker'])
def content_handler(message: Message):
    if message.chat.type == "private":
        print("Private chat")
    elif message.chat.type in ["group", "supergroup"]:
        print("Group chat")
    if message.chat.type == "private" and message.content_type == "text":
        bot.send_message(
            GROUP_ID,
            f"👤 {message.from_user.first_name}\n\n{message.text}"
        )

bot.infinity_polling()