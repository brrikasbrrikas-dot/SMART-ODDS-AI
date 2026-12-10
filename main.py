
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.environ.get("BOT_TOKEN")
RENDER_URL = os.environ.get("RENDER_EXTERNAL_URL")
PORT = int(os.environ.get("PORT", "10000"))


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 SMART ODDS AI\n\n"
        "مرحباً بك!\n"
        "مشروع تجريبي لتحليل الاحتمالات الرياضية.\n\n"
        "📊 نعمل على تطوير التحليل الإحصائي.\n"
        "⚠️ لا توجد ضمانات للربح.\n\n"
        "اكتب /help للمساعدة."
    )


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
        "بوت تجريبي لتحليل الاحتمالات الرياضية."
    )


def main():
    if not TOKEN or not RENDER_URL:
        raise RuntimeError("BOT_TOKEN or RENDER_EXTERNAL_URL is missing")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))

    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path="telegram",
        webhook_url=f"{RENDER_URL}/telegram",
    )


if __name__ == "__main__":
    main()
