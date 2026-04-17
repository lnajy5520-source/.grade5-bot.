import logging
import os
import asyncio
from threading import Thread
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters
from openai import OpenAI

# إعدادات البوت
TOKEN = "7798370178:AAGPm4NY9xX6tBmiyaptUDawW4xFTlPTcd4"
client = OpenAI()

# خادم ويب للبقاء حياً 24/7
app = Flask(__name__)

@app.route('/')
def home():
    return "البوت يعمل بنجاح! 🇦🇪"

def run_web():
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

async def start(update, context):
    keyboard = [
        [InlineKeyboardButton("📚 الكتب المدرسية", callback_data='books')],
        [InlineKeyboardButton("🤖 حل الواجبات", callback_data='ai_solve')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text('مرحباً بك في بوت الصف الخامس الإماراتي! 🇦🇪\nأنا جاهز لمساعدتك الآن:', reply_markup=reply_markup)

async def handle_message(update, context):
    if not update.message: return
    try:
        res = client.chat.completions.create(model="gpt-4.1-mini", messages=[{"role": "user", "content": update.message.text}])
        await update.message.reply_text(res.choices[0].message.content)
    except:
        await update.message.reply_text("أهلاً بك! أرسل لي سؤالك وسأساعدك فوراً.")

if __name__ == '__main__':
    Thread(target=run_web).start()
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT | filters.PHOTO, handle_message))
    application.run_polling(drop_pending_updates=True)
