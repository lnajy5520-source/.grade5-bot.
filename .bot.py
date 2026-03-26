import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters

# إعدادات البوت
TOKEN = "7798370178:AAGPm4NY9xX6tBmiyaptUDawW4xFTlPTcd4"

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# القوائم والمواد
SUBJECTS = ["لغة عربية", "رياضيات", "علوم", "تربية إسلامية", "دراسات اجتماعية", "لغة إنجليزية"]
TERMS = {"1": "الفصل الأول", "2": "الفصل الثاني", "3": "الفصل الثالث"}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("الفصل الأول 1️⃣", callback_data='term_1')],
        [InlineKeyboardButton("الفصل الثاني 2️⃣", callback_data='term_2')],
        [InlineKeyboardButton("الفصل الثالث 3️⃣", callback_data='term_3')],
        [InlineKeyboardButton("📸 حل صورة / ملف", callback_data='solve_media')],
        [InlineKeyboardButton("🌐 منصة ألف / البوابة", callback_data='alef_platform')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("👋 أهلاً بك في بوت الصف الخامس المطور!\nاختر الفصل الدراسي أو الخدمة المطلوبة:", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data.startswith('term_'):
        term_num = data.split('_')[1]
        keyboard = [[InlineKeyboardButton(sub, callback_data=f'get_{term_num}_{sub}')] for sub in SUBJECTS]
        keyboard.append([InlineKeyboardButton("🔙 العودة", callback_data='main_menu')])
        await query.edit_message_text(f"📚 اختر المادة - {TERMS[term_num]}:", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data.startswith('get_'):
        parts = data.split('_')
        term, subject = parts[1], parts[2]
        await query.edit_message_text(f"⏳ جاري البحث عن كتب وملخصات {subject}...\nسيتم إرسال الملفات بصيغة PDF مباشرة هنا قريباً.")

    elif data == 'alef_platform':
        await query.edit_message_text("🌐 خدمة أتمتة منصة ألف.\nيرجى إرسال الإيميل والباسورد بهذا الشكل:\n`الايميل: مثال@alef.ae`\n`الباسورد: 123456`\nوسأقوم بالدخول والحل تلقائياً.")

    elif data == 'solve_media':
        await query.edit_message_text("📸 أرسل صورة السؤال أو ملف PDF وسأقوم بحله لك فوراً بالذكاء الاصطناعي.")

    elif data == 'main_menu':
        await start(update, context)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo or update.message.document:
        await update.message.reply_text("⏳ جاري تحليل الملف وحل السؤال بالذكاء الاصطناعي... يرجى الانتظار.")
    else:
        text = update.message.text
        if "الايميل:" in text and "الباسورد:" in text:
            await update.message.reply_text("✅ تم استلام بيانات المنصة. جاري محاولة الدخول والحل تلقائياً...")
        else:
            await update.message.reply_text("❓ عذراً، لم أفهم طلبك. استخدم القوائم أو أرسل صورة لحلها.")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.ALL, handle_message))
    print("البوت يعمل الآن بنجاح...")
    app.run_polling()
