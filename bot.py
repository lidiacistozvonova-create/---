import asyncio
import aiohttp
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

BOT_TOKEN = "https://script.google.com/macros/s/AKfycbwOsCcchX7WUUf8ZyepeTrw5KJP7OeJnpv-EYrCgfgrW0ziSPL5wQqQX9ZL61Xp2Qap/exec"
GOOGLE_SCRIPT_URL = "https://docs.google.com/spreadsheets/d/1kWo2OEpFiaHDApVclQqWtNcNBYhthDmKaul14Qfup5k/edit?hl=ru&gid=1370296368#gid=1370296368"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

class Form(StatesGroup):
    name_age = State()
    city = State()
    contact = State()
    experience = State()
    format = State()

@dp.message(CommandStart())
async def cmd_start(message: types.Message, state: FSMContext):
    await state.set_state(Form.name_age)
    await message.answer("1️⃣ Введи имя и возраст")

@dp.message(Form.name_age)
async def process_name_age(message: types.Message, state: FSMContext):
    await state.update_data(name_age=message.text)
    await state.set_state(Form.city)
    await message.answer("2️⃣ Страна и город проживания")

@dp.message(Form.city)
async def process_city(message: types.Message, state: FSMContext):
    await state.update_data(city=message.text)
    await state.set_state(Form.contact)
    await message.answer("3️⃣ Твой Telegram-контакт")

@dp.message(Form.contact)
async def process_contact(message: types.Message, state: FSMContext):
    await state.update_data(contact=message.text)
    await state.set_state(Form.experience)
    await message.answer("4️⃣ Был ли опыт создания ugc контента? если да, то опиши его в одном сообщении")

@dp.message(Form.experience)
async def process_experience(message: types.Message, state: FSMContext):
    await state.update_data(experience=message.text)
    await state.set_state(Form.format)
    await message.answer("5️⃣ Есть ли формат, в котором у тебя получается снимать лучше всего (разговорные, переодевашки, макияж, экспертные) - опиши одним сообщением")

@dp.message(Form.format)
async def process_format(message: types.Message, state: FSMContext):
    data = await state.update_data(format=message.text)
    
    async with aiohttp.ClientSession() as session:
        await session.post(GOOGLE_SCRIPT_URL, json=data)
        
    await state.clear()
    await message.answer("Спасибо! Твоя анкета успешно отправлена ✅")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
