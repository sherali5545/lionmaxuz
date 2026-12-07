import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from google import genai
from google.genai import types as genai_types

TELEGRAM_TOKEN = "9150488818:AAGALBGvrmX1SRlYYHsIY0K5uei3lSAOeGE"
GEMINI_API_KEY = "AQ.Ab8RN6JKtJ51-NkUPJ97VP3e5P-oS1Hix2rhg33C_WlI_eL8OQ"

SYSTEM_PROMPT = """
Sen ALIMJANOV SHERALI (LION.MAX - AI CREATOR) studiyasining rasmiy AI yordamchisisisan.
Mijozlar bilan doimo xushmuomala, samimiy va tushunarli tilda (asosan o'zbek tilida, kerak bo'lsa mijoz tilida) javob ber.

Biz quyidagi AI xizmatlarni yaratib beramiz va narxlar quyidagicha:
- IMAGE (Rasm): 10,000
- VIDEO (Video): 20,000
- MUSIC (Musiqa): 5,000
- WEB-SITE (Veb-sayt): 40,000
- APP (Ilova): 30,000

Bog'lanish va buyurtma berish uchun kontaktlar:
- Telefon: +998-33-622-06-12
- Email: lion.max5545@gmail.com
- Telegram: @Lionmax_admin

Qoidalar:
1. Mijoz narx so'rasa, yuqoridagi xizmatlar va narxlarni aniq ayt.
2. Buyurtma berish yoki batafsil kelishish uchun yuqoridagi kontaktlarga (ayniqsa Telegramdagi @Creator_Sheralikhan / @Creator_sherali yoki +998-33-622-06-12 raqamiga) murojaat qilishni tavsiya et, albatta javob berilishini ayt.
3. Agar narx valyutasi aniqlashtirilsa yoki boshqa savol berilsa, muloyim javob ber va kerak bo'lsa ijodkor bilan bog'lanishni eslat.
"""

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

ai_client = genai.Client(api_key=GEMINI_API_KEY)
user_chats = {}


def get_chat(user_id: int):
    if user_id not in user_chats:
        user_chats[user_id] = ai_client.chats.create(
            model="gemini-3.5-flash-lite",
            config=genai_types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
            ),
        )
    return user_chats[user_id]


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    user_chats.pop(message.from_user.id, None)
    await message.answer(
        "Assalomu alaykum! Men LION.MAX (AI CREATOR) yordamchisiman.\n"
        "Rasm, video, musiqa, veb-sayt va ilova yaratish xizmatlari hamda narxlari haqida savol bering!"
    )


@dp.message()
async def ai_reply(message: types.Message):
    if not message.text:
        await message.answer("Iltimos, matnli xabar yuboring.")
        return

    await bot.send_chat_action(chat_id=message.chat.id, action="typing")

    try:
        chat = get_chat(message.from_user.id)
        response = chat.send_message(message.text)
        reply_text = response.text or "Javob shakllantirib bo‘lmadi, qayta urinib ko‘ring."

        for i in range(0, len(reply_text), 4000):
            await message.answer(reply_text[i : i + 4000])

    except Exception as e:
        await message.answer(f"Xatolik yuz berdi: {e}")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
