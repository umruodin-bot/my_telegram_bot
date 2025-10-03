from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import csv
import os

TOKEN = "8285358648:AAG5z0MkVuN6y-kOwsZGjJbxliOxvZ0QioI"  # твой токен
OWNER_ID = 5742218801  # твой Telegram ID

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[KeyboardButton("📱 Отправить номер телефона", request_contact=True)]]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=True, resize_keyboard=True)
    await update.message.reply_text(
        "Привет! Чтобы получить доступ к курсу, отправь свой номер телефона 👇",
        reply_markup=reply_markup
    )

# Обработка контакта
async def contact_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    contact = update.message.contact
    phone = contact.phone_number
    user_id = update.message.from_user.id

    # Сохраняем номер в CSV
    file_exists = os.path.isfile('phones.csv')
    with open('phones.csv', 'a', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        if not file_exists:
            writer.writerow(['user_id', 'phone'])
        writer.writerow([user_id, phone])

    # Отправляем номер себе в ЛС
    await context.bot.send_message(
        chat_id=OWNER_ID,
        text=f"Пользователь {user_id} отправил номер: {phone}"
    )

    await update.message.reply_text(
        "Спасибо! Вот ссылка на курс: https://t.me/tasteful_russian 🎉",
        reply_markup=ReplyKeyboardRemove()
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.CONTACT, contact_handler))

    print("Бот запущен...")
    app.run_polling()
