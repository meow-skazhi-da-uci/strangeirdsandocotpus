import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

BOT_TOKEN = "8312517608:AAFsnai9Ifxj334XoXA-SYyMJRzaE19h-UQ"
CHANNEL_URL = "https://t.me/CasesRoyal"
MINI_APP_URL = "https://your-netlify-site.netlify.app"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):
    kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [
                types.InlineKeyboardButton(
                    text="📢 Наш канал",
                    url=CHANNEL_URL
                )
            ],
            [
                types.InlineKeyboardButton(
                    text="🎰 Открыть NFT рулетку",
                    web_app=types.WebAppInfo(url=MINI_APP_URL)
                )
            ]
        ]
    )

    await message.answer(
        text=(
            "Добро пожаловать 👋\n\n"
            "🎁 Крути NFT-рулетку\n"
            "⭐ Используй Telegram Stars\n\n"
            "👇 Выбери действие:"
        ),
        reply_markup=kb
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
