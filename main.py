import os
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from aiogram.types import WebAppInfo

TOKEN = "8677053464:AAHx5FyJNzBtfbuh7NC0sjo39XfTGbPEDDE"
# Railway'da saytni joylagandan keyin URL'ni shu yerga qo'yasiz
WEB_APP_URL = "https://hamstercombatcoin.netlify.app" 

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("O'yinni boshlash 🐹", web_app=WebAppInfo(url=WEB_APP_URL)))
    
    await message.answer(
        "Xush kelibsiz! Hamster Kombat uslubidagi o'yinni boshlash uchun pastdagi tugmani bosing:",
        reply_markup=markup
    )

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
