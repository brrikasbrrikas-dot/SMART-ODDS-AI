import os
import hmac
import secrets
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, HTTPException
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")
RENDER_EXTERNAL_URL = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")
PORT = int(os.getenv("PORT", "10000"))

# A fresh secret is generated on each startup and registered with Telegram.
# Telegram sends it back in the webhook request header.
WEBHOOK_SECRET = secrets.token_urlsafe(32)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 SMART ODDS AI\n\n"
        "مرحباً بك!\n"
        "أنا بوت تجريبي لحساب وتحليل الاحتمالات.\n\n"
        "الأوامر:\n"
        "/help - المساعدة\n"
        "/multiply 1.20 1.25 - حساب حاصل ضرب احتمالين\n"
        "/about - معلومات المشروع\n\n"
        "⚠️ الحساب الرياضي لا يضمن الربح، ولا يقدم هذا الإصدار ترشيحات مباريات."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📘 الأوامر المتاحة:\n\n"
        "/start - تشغيل البوت\n"
        "/help - عرض المساعدة\n"
        "/about - معلومات عن البوت\n"
        "/multiply رقم1 رقم2 - ضرب احتمالين\n\n"
        "مثال:\n"
        "/multiply 1.20 1.25\n"
        "الناتج: 1.50"
    )


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "SMART ODDS AI\n"
        "نسخة أولية تجريبية.\n"
        "نطوّر حاليًا أدوات الحساب، ثم ندرس ربط مصادر بيانات رياضية موثوقة."
    )


async def multiply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 2:
        await update.message.reply_text(
            "اكتب احتمالين بعد الأمر.\n"
            "مثال: /multiply 1.20 1.25"
        )
        return

    try:
        first, second = (float(value.replace(",", ".")) for value in context.args)
    except ValueError:
        await update.message.reply_text("يرجى إدخال رقمين صحيحين، مثل: /multiply 1.20 1.25")
        return

    if first <= 1 or second <= 1:
        await update.message.reply_text("يجب أن يكون كل احتمال أكبر من 1.")
        return

    combined = first * second
    await update.message.reply_text(
        f"📊 حساب الاحتمالين\n\n"
        f"الأول: {first:.2f}\n"
        f"الثاني: {second:.2f}\n"
        f"الناتج: {combined:.2f}\n\n"
        f"{'✅ يقع ضمن المجال 1.40 إلى 1.50.' if 1.40 <= combined <= 1.50 else 'ℹ️ الناتج خارج المجال المستهدف 1.40 إلى 1.50.'}\n\n"
        "هذا حساب رياضي فقط، وليس توصية بالمراهنة أو ضمانًا للربح."
    )


@asynccontextmanager
async def lifespan(api: FastAPI):
    if not BOT_TOKEN:
        raise RuntimeError("Missing BOT_TOKEN environment variable.")
    if not RENDER_EXTERNAL_URL:
        raise RuntimeError("Missing RENDER_EXTERNAL_URL environment variable.")

    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("about", about))
    application.add_handler(CommandHandler("multiply", multiply))

    await application.initialize()
    await application.bot.set_webhook(
        url=f"{RENDER_EXTERNAL_URL}/telegram",
        secret_token=WEBHOOK_SECRET,
        allowed_updates=Update.ALL_TYPES,
    )
    await application.start()
    api.state.telegram_application = application

    yield

    await application.stop()
    await application.shutdown()


api = FastAPI(title="SMART ODDS AI", lifespan=lifespan)


@api.get("/")
async def home():
    return {"service": "SMART ODDS AI", "status": "running"}


@api.get("/health")
async def health():
    return {"status": "ok"}


@api.post("/telegram")
async def telegram_webhook(request: Request):
    supplied_secret = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
    if not hmac.compare_digest(supplied_secret, WEBHOOK_SECRET):
        raise HTTPException(status_code=403, detail="Invalid webhook secret")

    try:
        payload = await request.json()
        update = Update.de_json(payload, request.app.state.telegram_application.bot)
        await request.app.state.telegram_application.process_update(update)
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Invalid Telegram update") from exc

    return {"ok": True}
