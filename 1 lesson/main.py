from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import asyncio
# import wikipedia
from default_keyboard import main_keyboard, course_keyboard, main_keyboard_ru, course_keyboard_ru

API_TOKEN = ''
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

photo = "https://www.itsec.ru/hubfs/hack212.jpg"
pdp_logo = "https://www.vhv.rs/dpng/d/514-5141448_hacking-logo-png-hacker-logo-png-transparent-png.png"
kontakt = "https://img.freepik.com/premium-vector/call-icon_1150490-241.jpg?semt=ais_hybrid&w=740&q=80"
python_logo = "https://www.citypng.com/public/uploads/preview/hd-python-logo-symbol-transparent-png-735811696257415dbkifcuokn.png"
frontend_logo = "https://w7.pngwing.com/pngs/257/475/png-transparent-web-development-html5-video-css3-software-development-frontend-web-development-thumbnail.png"
robotexnika_logo = "https://attachments-cdn-s.coub.com/coub_storage/media_block/cw_image/d142b07fa11/434b0c1435cb4aad3d64e/1513536350_1513536322_vjgldx_att-url-download.jpg"
scratch_logo = "https://i.pinimg.com/736x/2b/ef/16/2bef160d8902774059431788ba4dcdf6.jpg"

mentors = {
    "Sultan Vilgelm Abob II": "https://i.scdn.co/image/ab67616d0000b2735cb651c4b651a080f3cdae9f",

}

@dp.message(F.text == "🇺🇿/🇷🇺 Til")
async def switch_keyboard(message: types.Message):
    if message.text == "🇺🇿/🇷🇺 Til":
        await message.answer("Вы переключились на русский язык.",
                                   reply_markup=main_keyboard_ru())


@dp.message(Command('start'))
async def send_message(message: types.Message):
    await message.answer_photo(photo=pdp_logo,
                               caption="Assalamu alaykum HDP Juniorga xush kelibsiz",
                               reply_markup=main_keyboard())


@dp.message(F.text == "Kompaniya haqida")
async def send_message(message: types.Message):
    await message.answer_photo(photo=photo,
                               caption="100 yillik tajribaga ega oquv sentr, 1 mln oquvchisi bor")



@dp.message(F.text == "Bizning mentorlar")
async def send_message(message: types.Message):
    for fullname, photo in mentors.items():
       await message.answer_photo(photo=photo,
                                  caption=f"Mentor: {fullname}")


@dp.message(F.text == "Kontaktlar")
async def send_message(message: types.Message):
       await message.answer_photo(photo=kontakt,
                                  caption=f"+998998887766")


@dp.message(F.text == "Kurslarimiz")
async def send_message(message: types.Message):
       await message.answer(text="Bizning kurslarimiz",
                            reply_markup=course_keyboard())

@dp.message(F.text == "Back")
async def send_message(message: types.Message):
       await message.answer(text="Ortga",
                            reply_markup=main_keyboard())

@dp.message(F.text == "Python")
async def send_message(message: types.Message):
       await message.answer_photo(photo=python_logo,
                                  caption="Mantiqiy fikrlash va dasturlash asoslari")

@dp.message(F.text == "Frontend")
async def send_message(message: types.Message):
       await message.answer_photo(photo=frontend_logo,
                                  caption="Veb dasturlashda dastalabki qadamlar")

@dp.message(F.text == "Robotexnika")
async def send_message(message: types.Message):
       await message.answer_photo(photo=robotexnika_logo,
                                  caption="Texnik ko’nikmalar va amaliy ishlar")


@dp.message(F.text == "Scratch")
async def send_message(message: types.Message):
       await message.answer_photo(photo=scratch_logo,
                                  caption="Vizual dasturlash orqali kreativ fikrlash")


@dp.message(F.text == "🇷🇺/🇺🇿 Язык")
async def switch_keyboard(message: types.Message):
    if message.text == "🇷🇺/🇺🇿 Язык":
        await message.answer("Siz o'zbek tiliga o'tdingiz.",
                                   reply_markup=main_keyboard())


@dp.message(F.text == "О компании")
async def send_message_ru_company(message: types.Message):
    await message.answer_photo(photo=photo,
                               caption="Учебный центр с 100-летним опытом, более 1 млн учеников")


@dp.message(F.text == "Наши менторы")
async def send_message_ru_mentors(message: types.Message):
    for fullname, photo in mentors.items():
       await message.answer_photo(photo=photo,
                                  caption=f"Ментор: {fullname}")


@dp.message(F.text == "Контакты")
async def send_message_ru_contacts(message: types.Message):
       await message.answer_photo(photo=kontakt,
                                  caption=f"+998998887766")


@dp.message(F.text == "Наши курсы")
async def send_message_ru_courses(message: types.Message):
       await message.answer(text="Наши курсы",
                            reply_markup=course_keyboard_ru())

@dp.message(F.text == "Назад")
async def send_message_ru_back(message: types.Message):
       await message.answer(text="Назад",
                            reply_markup=main_keyboard_ru())

@dp.message(F.text == "Пайтон")
async def send_message_ru_python(message: types.Message):
       await message.answer_photo(photo=python_logo,
                                  caption="Основы логического мышления и программирования")

@dp.message(F.text == "Фронтенд")
async def send_message_ru_frontend(message: types.Message):
       await message.answer_photo(photo=frontend_logo,
                                  caption="Первые шаги в веб-разработке")

@dp.message(F.text == "Робототехника")
async def send_message_ru_robot(message: types.Message):
       await message.answer_photo(photo=robotexnika_logo,
                                  caption="Технические навыки и практическая работа")


@dp.message(F.text == "Скратч")
async def send_message_ru_scratch(message: types.Message):
       await message.answer_photo(photo=scratch_logo,
                                  caption="Креативное мышление через визуальное программирование")



async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())




# @dp.message()
# async def send_message(message: types.Message):
#     data = wikipedia.summary(message.text)
#     if data:
#         await message.answer(text=data)
#     else:
#         await message.answer(text="Xatolik")



# @dp.message(F.text == "Help")
# async def send_message(message: types.Message):
#     await message.answer("Yordam uchun lichkaga yozing: @vayvayvay228w")
#
#
# @dp.message(F.text == "About me")
# async def send_message(message: types.Message):
#     await message.answer(text="Men haqimda ma'lumot",
#                          reply_markup=about_keyboard())
#
#
# @dp.message(F.text == "Fullname")
# async def send_message(message: types.Message):
#     await message.answer(text="Sultan Vilgelm Aboba II")
#
# @dp.message(F.text == "Job")
# async def send_message(message: types.Message):
#     await message.answer(text="Hacker")
#
#
# @dp.message(F.text == "Back")
# async def send_message(message: types.Message):
#     await message.answer(text="Men haqimda ma'lumot",
#                          reply_markup=main_keyboard())










# @dp.message(F.photo)
# async def menu_handler(message: types.Message):
#     await message.reply("Siz rasm yubordingiz")
#
#
# @dp.message(F.video)
# async def menu_handler(message: types.Message):
#     await message.reply("Siz video yubordingiz")
#
#
# @dp.message(F.dokument)
# async def menu_handler(message: types.Message):
#     await message.reply("Siz dokument yubordingiz")
#
#
# @dp.message(F.location)
# async def menu_handler(message: types.Message):
#     await message.reply("Siz locatsiya yubordingiz")
#
# @dp.message(F.forward_date)
# async def menu_handler(message: types.Message):
#     await message.reply("boshqa foydalanuvchini xabarni yubordingiz")
#
# # @dp.message()
# # async def echo_handler(message: types.Message):
# #     await message.answer(message.text)
#
#
# list = ["ahmoq", "jinni", "odobsiz"]
# @dp.message(F.text.func(lambda text: any(word in text.lower() for word in list)))
# async def handle_insult(message: types.Message):
#         await message.reply("iltimos, odobli boling")