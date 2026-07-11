import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.utils.keyboard import ReplyKeyboardBuilder

# Bot tokeni
TOKEN = "8985682797:AAGWzxDsxYEQSKsbvMm_U3W4Wqr7QOnaG34"

# Bot va Dispatcher
bot = Bot(token="8985682797:AAGWzxDsxYEQSKsbvMm_U3W4Wqr7QOnaG34")
dp = Dispatcher()


# Asosiy menyu
def main_menu():
    kb = ReplyKeyboardBuilder()
    kb.button(text="🎬 Seriallar")
    kb.adjust(1)
    return kb.as_markup(resize_keyboard=True)


# Seriallar menyusi
def serials_menu():
    kb = ReplyKeyboardBuilder()

    kb.button(text="🎬 Unutilmas 6 kun - 1-qism")
    kb.button(text="🎬 Unutilmas 6 kun - 2-qism")
    kb.button(text="⬅️ Orqaga")

    kb.adjust(1)

    return kb.as_markup(resize_keyboard=True)


# /start
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "🎬 ASIFL MEDIA\n\n"
        "Xush kelibsiz!\n\n"
        "Kerakli bo'limni tanlang.",
        reply_markup=main_menu()
    )


# Seriallar tugmasi
@dp.message(F.text == "🎬 Seriallar")
async def serials(message: Message):
    await message.answer(
        "📺 Kerakli qismni tanlang:",
        reply_markup=serials_menu()
    )


# 1-qism
@dp.message(F.text == "🎬 Unutilmas 6 kun - 1-qism")
async def part1(message: Message):
    await message.answer(
        "🎬 Bu yerga 'Unutilmas 6 kun' serialining 1-qismi yuboriladi."
    )


# 2-qism
@dp.message(F.text == "🎬 Unutilmas 6 kun - 2-qism")
async def part2(message: Message):
    await message.answer(
        "🎬 Bu yerga 'Unutilmas 6 kun' serialining 2-qismi yuboriladi."
    )


# Orqaga
@dp.message(F.text == "⬅️ Orqaga")
async def back(message: Message):
    await message.answer(
        "🏠 Asosiy menyu",
        reply_markup=main_menu()
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())