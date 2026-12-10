
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = """
🤖 SMART ODDS AI

مرحباً بك!

بوت لتحليل احتمالات المباريات رياضياً.

📊 خصائص المشروع:
• تحليل رياضي وإحصائي
• اختيار رياضتين أو أكثر
• حساب الاحتمالات المجمعة
• تقارير باللغة العربية

⚠️ التحليلات تجريبية ولا تضمن الربح.

استخدم /help لمعرفة الأوامر.
"""
    await update.message.reply_text(message)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "الأوامر المتاحة:\n"
        "/start - تشغيل البوت\n"
        "/help - المساعدة\n"
        "/about - معلومات المشروع"
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SMART ODDS AI\n"
        "مشروع تجريبي لتحليل الاحتمالات الرياضية."
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))
    app.run_polling()

if __name__ == "__main__":
    main()
