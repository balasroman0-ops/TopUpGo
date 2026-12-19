import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message, WebAppInfo

TOKEN = "9132474012:AAFypa0GtPO_vsuvhvTM4SHbdKwVz6tsaPU"
MINI_APP_URL = "https://balasroman0-ops.github.io/TopUpGo/?v=5"

dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Открыть TopUpGo", web_app=WebAppInfo(url=MINI_APP_URL))]
        ]
    )
    await message.answer(
        "Вы можете зайти в приложении благодаря кнопки возле вашей текстовой строки",
        reply_markup=kb,
    )


async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())