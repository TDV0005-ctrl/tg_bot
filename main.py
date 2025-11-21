from db import create_db
from bot import bot

if __name__ == "__main__":
    create_db()
    print("Бот запущен!")
    bot.polling(none_stop=True)
