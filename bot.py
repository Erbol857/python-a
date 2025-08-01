# import telebot

# from time import sleep # ответ бота через 2 секунду

# TOKEN = '8248963408:AAHdIVFttDz7n0RDEG7hNTu7Lgxld9kZa1c'  # токен бота

# bot = telebot.TeleBot(TOKEN) # создание объекта бота

# @bot.message_handler(commands=['start']) # обработка команды /start
# def start(message):
#     bot.send_message(message.chat.id, 'Привет! Я бот, который отвечает на команды. Напиши /help для получения списка команд.')

# @bot.message_handler(content_types = ['text']) # обработка команды /help
# def text(message):
#     if message.text == "привет" or message.text == "Привет":
#         bot.send_message(message.from_user.id, 'Привет! Как дела?')
#     elif message.text == "все хорошо":
#         sleep(0)
#         bot.send_message(message.from_user.id, 'Все отлично! А у тебя?')

#     elif message.text == "Какие новости?" or message.text == "какие новости?":
#         sleep(0)
#         bot.send_message(message.from_user.id, 'пока нет новостей, но скоро будут!')

#     elif message.text == "Что делаешь" or message.text == "что делаешь":
#         sleep(0)
#         bot.send_message(message.from_user.id, 'Думаю о тебе!')
#     else:
#         bot.send_message(message.from_user.id, 'ошибка')

# bot.infinity_polling()

# from telegram import Update
# from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# TOKEN = "7599891415:AAEgTUKIX-ylW745ozo2eszhccf8YFa6p5g"  # <-- Вставьте сюда ваш токен

# # Команда /help
# async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     text = (
#         "Доступные команды:\n"
#         "/help — показать это сообщение\n"
#         "/about — информация о боте\n"
#         "Сайт — получить интересную ссылку\n"
#         "Фото — получить изображение"
#     )
#     await update.message.reply_text(text)

# # Команда /about
# async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text("Этот бот создан в учебных целях. 🤖")

# # Сообщение "Сайт"
# async def handle_site(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text("Вот интересный сайт: https://www.khanacademy.org")

# # Сообщение "Фото"
# async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     photo_url = "https://picsum.photos/400"  # Случайная картинка
#     await update.message.reply_photo(photo=photo_url)

# # Обработка всех сообщений
# async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     text = update.message.text.lower()
#     if "сайт" in text:
#         await handle_site(update, context)
#     elif "фото" in text:
#         await handle_photo(update, context)
#     else:
#         await update.message.reply_text("Не понял сообщение. Напиши /help для списка команд.")

# # Основной запуск
# async def main():
#     app = ApplicationBuilder().token(TOKEN).build()

#     app.add_handler(CommandHandler("help", help_command))
#     app.add_handler(CommandHandler("about", about_command))
#     app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

#     print("Бот запущен...")
#     await app.run_polling()

# if __name__  == "main":
#     import asyncio
#     asyncio.run(main())

