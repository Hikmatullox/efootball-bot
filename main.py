from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio

import os

BOT_TOKEN = os.getenv("8668583040:AAGvriN-d9UcTQP6cfp-dEDUpgXt4MGLPVE")

TOKEN = "8668583040:AAGvriN-d9UcTQP6cfp-dEDUpgXt4MGLPVE"
CHANNEL_ID = "@gamesakkshop"

bot = Bot(TOKEN)
dp = Dispatcher(storage=MemoryStorage())
router = Router()
dp.include_router(router)

class SellForm(StatesGroup):
    photo = State()
    price = State()
    trade = State()
    google = State()
    info = State()

class BuyForm(StatesGroup):
    account = State()
    budget = State()
    info = State()

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💰 Akk sotaman")],
        [KeyboardButton(text="🛒 Akk sotib olaman")]
    ],
    resize_keyboard=True
)

trade_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="Ha"), KeyboardButton(text="Yo'q")]],
    resize_keyboard=True
)

google_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="Toza")],
              [KeyboardButton(text="Biriktirilgan")]],
    resize_keyboard=True
)

async def check_username(message):
    if not message.from_user.username:
        await message.answer(
            "❌ Username qo'ying.\nTelegram -> Settings -> Username"
        )
        return False
    return True

@router.message(F.text == "/start")
async def start(message: Message):
    await message.answer("EFOOTBALL SHOP BOT", reply_markup=menu)

@router.message(F.text == "💰 Akk sotaman")
async def sell_start(message: Message, state: FSMContext):
    if not await check_username(message):
        return
    await state.set_state(SellForm.photo)
    await message.answer("📸 Akkount rasmini yuboring")

@router.message(SellForm.photo, F.photo)
async def sell_photo(message: Message, state: FSMContext):
    await state.update_data(photo=message.photo[-1].file_id)
    await state.set_state(SellForm.price)
    await message.answer("💵 Narxni kiriting")

@router.message(SellForm.price)
async def sell_price(message: Message, state: FSMContext):
    await state.update_data(price=message.text)
    await state.set_state(SellForm.trade)
    await message.answer("♻️ Obmen bormi?", reply_markup=trade_kb)

@router.message(SellForm.trade)
async def sell_trade(message: Message, state: FSMContext):
    await state.update_data(trade=message.text)
    await state.set_state(SellForm.google)
    await message.answer("⚠️ Google/Game Center holati", reply_markup=google_kb)

@router.message(SellForm.google)
async def sell_google(message: Message, state: FSMContext):
    await state.update_data(google=message.text)
    await state.set_state(SellForm.info)
    await message.answer("📋 Qo'shimcha ma'lumot kiriting")

@router.message(SellForm.info)
async def sell_finish(message: Message, state: FSMContext):
    data = await state.get_data()
    username = f"@{message.from_user.username}"

    caption = f"""🎮 #SOTILADI

💵 Narx: {data['price']}

♻️ Obmen: {data['trade']}

⚠️ Google & Game Center: {data['google']}

📋 Qo'shimcha ma'lumot:
{message.text}

📞 Murojaat uchun:
{username}

♻️ OLDI SOTDI GARANT ADMIN

▪️ @sanjarbekovh

🔻 ELON BERISH UCHUN BOTIMIZ
@akk_efootballshop_bot
"""

    await bot.send_photo(CHANNEL_ID, data["photo"], caption=caption)
    await message.answer("✅ E'lon joylandi", reply_markup=menu)
    await state.clear()

@router.message(F.text == "🛒 Akk sotib olaman")
async def buy_start(message: Message, state: FSMContext):
    if not await check_username(message):
        return
    await state.set_state(BuyForm.account)
    await message.answer("🎮 Qanday akk qidiryapsiz?")

@router.message(BuyForm.account)
async def buy_account(message: Message, state: FSMContext):
    await state.update_data(account=message.text)
    await state.set_state(BuyForm.budget)
    await message.answer("💵 Byudjet qancha?")

@router.message(BuyForm.budget)
async def buy_budget(message: Message, state: FSMContext):
    await state.update_data(budget=message.text)
    await state.set_state(BuyForm.info)
    await message.answer("📋 Qo'shimcha ma'lumot kiriting")

@router.message(BuyForm.info)
async def buy_finish(message: Message, state: FSMContext):
    data = await state.get_data()
    username = f"@{message.from_user.username}"

    text = f"""🛒 #SOTIB_OLAMAN

🎮 Kerakli akk:
{data['account']}

💵 Byudjet:
{data['budget']}

📋 Qo'shimcha ma'lumot:
{message.text}

📞 Bog'lanish uchun:
{username}

♻️ OLDI SOTDI GARANT ADMIN

▪️ @sanjarbekovh

🔻 ELON BERISH UCHUN BOTIMIZ
@akk_efootballshop_bot
"""

    await bot.send_message(CHANNEL_ID, text)
    await message.answer("✅ So'rov kanalga joylandi", reply_markup=menu)
    await state.clear()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
