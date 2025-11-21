import telebot
from telebot import types
from db import get_products, get_total_products

TOKEN = "8436130882:AAFRLgJDLQ2YaAo4GNbpCb-YDJdqUztx83g"
bot = telebot.TeleBot(TOKEN)

user_state = {}


@bot.message_handler(commands=["start"])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn = types.KeyboardButton("Вывести товары")
    markup.add(btn)

    bot.send_message(
        message.chat.id,
        "Привет! Нажми кнопку, чтобы вывести товары.",
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "Вывести товары")
def ask_amount(message):
    total = get_total_products()
    bot.send_message(
        message.chat.id,
        f"Всего товаров: {total}\nСколько вывести? Введи число."
    )
    user_state[message.chat.id] = "awaiting_number"


@bot.message_handler(func=lambda m: True)
def handle_number(message):
    chat_id = message.chat.id

    if user_state.get(chat_id) != "awaiting_number":
        return

    if not message.text.isdigit():
        bot.send_message(chat_id, "Введите число!")
        return

    num = int(message.text)
    total = get_total_products()

    if num > total:
        bot.send_message(chat_id, f"Ошибка: можно вывести максимум {total} товаров!")
        return

    items = get_products(num)
    text = f"🐱‍ Вывожу первые {num} товаров:\n\n"

    for item in items:
        text += f"{item[0]}. {item[1]}\n💵 Цена: {item[2]} руб.\n📦 Кол-во: {item[3]}\n\n"

    bot.send_message(chat_id, text)

    user_state[chat_id] = None