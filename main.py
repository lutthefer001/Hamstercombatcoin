import logging
import asyncio
from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import WebAppInfo, InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.exceptions import BotBlocked, TelegramAPIError

# --- SOZLAMALAR ---
# @BotFather dan olingan token
API_TOKEN = '8677053464:AAHx5FyJNzBtfbuh7NC0sjo39XfTGbPEDDE'

# Mini App joylashtirilgan sayt manzili (https bo'lishi shart)
WEB_APP_URL = '8677053464:AAHx5FyJNzBtfbuh7NC0sjo39XfTGbPEDDE'

# Loggingni sozlash (xatoliklarni kuzatish uchun)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Bot va Dispatcher obyektlari
bot = Bot(token=API_TOKEN, parse_mode=types.ParseMode.HTML)
dp = Dispatcher(bot)

# --- KLAVIATURALAR ---

def get_main_keyboard():
    """Asosiy menyu tugmalari"""
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    web_app = WebAppInfo(url=WEB_APP_URL)
    markup.add(KeyboardButton("🎮 O'yinni boshlash", web_app=web_app))
    markup.add(KeyboardButton("📊 Statistika"), KeyboardButton("📜 Qo'llanma"))
    return markup

def get_inline_play_keyboard():
    """Xabar ichidagi Inline o'yin tugmasi"""
    markup = InlineKeyboardMarkup()
    web_app = WebAppInfo(url=WEB_APP_URL)
    markup.add(
        InlineKeyboardButton(
            text="🐹 Hamster Kombatni ochish", 
            web_app=web_app
        )
    )
    markup.add(
        InlineKeyboardButton(text="📢 Kanalimiz", url="https://t.me/your_channel")
    )
    return markup

# --- HANDLERLAR (BUYRUQLAR) ---

@dp.message_handler(commands=['start'])
async def cmd_start(message: types.Message):
    """/start buyrug'i uchun handler"""
    user_name = message.from_user.first_name
    welcome_text = (
        f"<b>Assalomu alaykum, {user_name}!</b> 🐹\n\n"
        "Unicorn Studio tomonidan yaratilgan <b>Hamster Kombat: Mythic Edition</b> botiga xush kelibsiz.\n\n"
        "Bu yerda siz o'z hamsteringizni rivojlantirishingiz va afsonaviy ligaga ko'tarilishingiz mumkin.\n"
        "O'yinni boshlash uchun quyidagi tugmani bosing!"
    )
    
    try:
        await message.answer(welcome_text, reply_markup=get_main_keyboard())
        # Inline tugmani ham yuborish (qo'shimcha qulaylik uchun)
        await message.answer("Tezkor kirish 👇", reply_markup=get_inline_play_keyboard())
    except TelegramAPIError as e:
        logger.error(f"Xatolik yuz berdi: {e}")

@dp.message_handler(lambda message: message.text == "📊 Statistika")
async def show_stats(message: types.Message):
    """Statistika tugmasi bosilganda"""
    await message.answer("📈 Hozirda o'yinda 10,000+ foydalanuvchi mavjud!")

@dp.message_handler(lambda message: message.text == "📜 Qo'llanma")
async def show_guide(message: types.Message):
    """Qo'llanma tugmasi bosilganda"""
    guide_text = (
        "📖 <b>O'yin qo'llanmasi:</b>\n\n"
        "1. Ekranni bosish (Tap) orqali tanga yig'ing.\n"
        "2. Multi-Tap orqali bir marta bosish kuchini oshiring.\n"
        "3. Yangi ligalarga ko'tarilib, ko'proq imkoniyatlarga ega bo'ling!"
    )
    await message.answer(guide_text)

@dp.message_handler(commands=['help'])
async def cmd_help(message: types.Message):
    await message.answer("Yordam kerakmi? O'yinni boshlash uchun /start bosing.")

# --- XATOLIKLARNI USHLASH ---

@dp.errors_handler()
async def global_error_handler(update, exception):
    """Global xatoliklarni ushlash mantiqi"""
    if isinstance(exception, BotBlocked):
        logger.info(f"Foydalanuvchi botni blokladi.")
        return True
    logger.exception(f"Kutilmagan xatolik: {exception}")
    return True

# --- BOTNI ISHGA TUSHIRISH ---

if __name__ == '__main__':
    print("Bot muvaffaqiyatli ishga tushdi...")
    try:
        executor.start_polling(dp, skip_updates=True)
    except (KeyboardInterrupt, SystemExit):
        pass
