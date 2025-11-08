import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, html, Router, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, BotCommand, ReplyKeyboardMarkup, KeyboardButton, FSInputFile

API = "8412621479:AAFmZI5yzrTaBwvxihcznc9reMC2XHRObLc"
dp = Dispatcher()

router=Router()
dp.include_router(router)
async def defoult(bot: Bot):
    commad = [
        BotCommand(command='start', description="Boshla"),
        BotCommand(command='help', description="Yordam  berish"),
        BotCommand(command='about', description="Ma`lumot berish")




    ]
    await bot.set_my_commands(commad)
MIT= [
    'ITlive haqida',
    'ITlive Ma`lumot',
    'Kurslar',
    'Mentor',
    'LOkatsiya',

]
Menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text=i)] for i in MIT
    ], resize_keyboard=True
)

@dp.message(Command('start'))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom, {html.bold(message.from_user.full_name)}!",reply_markup=Menu)

@dp.message(Command('help'))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom, Sizga qanday yordam bera olaman murojaat uchun @asomidd1n_3!")

@dp.message(Command('about'))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom")

@dp.message(F.text.in_(MIT))
async def Menu_javob(m: Message) -> None:
    T=m.text
    if T==MIT[0]:
        await m. answer ("""
<b>ITLive haqida qisqacha maʼlumot</b>

<b>ITLive</b> — bu yoshlar uchun mo‘ljallangan zamonaviy IT o‘quv markazi bo‘lib, 2020-yilda Guliston yoshlar markazida tashkil etilgan. Markazning asosiy maqsadi — yoshlarni raqamli texnologiyalar, dasturlash, robototexnika va axborot texnologiyalari sohasida chuqur bilim va amaliy ko‘nikmalarga ega mutaxassis sifatida tayyorlashdir.

Tashkil topganidan buyon ITLive ko‘plab kurslar (C++, Python, web dasturlash, grafik dizayn, ofis dasturlari va boshqalar) orqali yuzlab o‘quvchilarni tayyorlagan. Markazda tajribali ustozlar, zamonaviy kompyuter texnikasi va qulay o‘quv muhiti mavjud.

Manzil: Guliston shahri, Yoshlar markazi binosi 
Tashkil etilgan yil: 2020 yillda
Yo‘nalishlar: Dasturlash, IT, robototexnika, dizayn, ofis dasturlari
        """)





    elif T==MIT[1]:
        img = FSInputFile('ASU.jpg')
        await m.answer_photo(photo=img, caption="""
        <b>ITLive</b> — bu yoshlar uchun mo‘ljallangan zamonaviy IT o‘quv markazi bo‘lib, 2020-yilda <i>Guliston yoshlar markazida</i> tashkil etilgan. Markazning asosiy maqsadi — yoshlarni raqamli texnologiyalar, dasturlash, robototexnika va axborot texnologiyalari sohasida chuqur bilim va amaliy ko‘nikmalarga ega mutaxassis sifatida tayyorlashdir.
        """)
    elif T==MIT[2]:
        await m.answer("3")
    elif T==MIT[3]:
        await m.answer("4")
    elif T==MIT[4]:
        await m. answer ("5")


@dp.message()
async def echo_handler(message: Message) -> None:
    try:
      msg=await message.answer("🐟")
      await msg.delete()
    except TypeError:
      await message.answer("👌")


async def main() -> None:
    bot = Bot(token=API, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())


