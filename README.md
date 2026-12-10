# SMART-ODDS-AI

نسخة أولية من بوت Telegram باللغة العربية.

## الأوامر
- `/start`
- `/help`
- `/about`
- `/multiply 1.20 1.25`

## إعداد Render Web Service
- Runtime: Python 3
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn main:api --host 0.0.0.0 --port $PORT`
- Environment Variable: `BOT_TOKEN` = رمز Telegram السري
- لا تضع الرمز في GitHub.

Render يوفّر `RENDER_EXTERNAL_URL` تلقائيًا لخدمات Web Service.

## تنبيه
هذه النسخة لا تتصل بمصدر بيانات مباريات ولا تنشئ ترشيحات. هي نسخة تشغيل أولية وحاسبة احتمالات فقط. الحساب لا يضمن الربح.
