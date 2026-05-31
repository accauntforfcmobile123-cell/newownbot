import asyncio
import json
from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery
)
from aiogram.filters import Command
from aiogram.types import FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.exceptions import TelegramBadRequest
from aiogram.client.default import DefaultBotProperties

TOKEN = "8628918745:AAHnccInezTQz3AngRySnOltSztzwbuO7Zo"
DB_FILE = "db.json"
ADMIN_ID = 8028555009

CHANNELS = [
    "@py_import"
]

bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(parse_mode="HTML")
)

dp = Dispatcher()

class ReklamaState(StatesGroup):
    photo = State()
    text = State()

#deflar
def load_db():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return {"subscribed": []}


def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)


db = load_db()


async def check_sub(user_id):
    try:
        for channel in CHANNELS:
            member = await bot.get_chat_member(channel, user_id)
            if member.status in ["left", "kicked"]:
                return False
        return True
    except:
        return False


@dp.message(Command("start"))
async def start_cmd(message: Message):

    user_id = str(message.from_user.id)

    # 🔥 agar oldin obuna bo'lgan bo'lsa
    if user_id in db["subscribed"]:
        await message.answer(
            "🔢 Raqamni yuboring"
        )
        return

    # ❗ birinchi marta
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📢 Kanal", url="https://t.me/py_import")],
            [InlineKeyboardButton(text="✅ Tasdiqlash", callback_data="check_sub")]
        ]
    )

    await message.answer(
        "🔐 Botdan foydalanish uchun kanalga obuna bo‘ling",
        reply_markup=kb
    )

@dp.callback_query(F.data == "check_sub")
async def check_sub_handler(callback: CallbackQuery):

    user_id = str(callback.from_user.id)

    if not await check_sub(callback.from_user.id):
        await callback.answer("❌ Obuna bo‘lmadingiz!", show_alert=True)
        return

    # 🔥 DB ga saqlash
    if user_id not in db["subscribed"]:
        db["subscribed"].append(user_id)
        save_db(db)

    await callback.message.edit_text(
        "🔢 Kerakli raqamni yuboring"
    )

    await callback.answer("✅ OK")
#chat gpt promtlar
@dp.message(F.text == "28")
async def number_28(message: Message):
    await message.answer(
        """
📚 <b>ChatGPT Promt - Disco</b>

<code>Преобразуй загруженное изображение в его гламурную версию в виде диско-шара, сохранив исходный силуэт, композицию, ключевые узнаваемые черты и тонкие тональные оттенки. Оформи его так, будто объект сделан из крошечных квадратных зеркальных плиток, как диско-шар 1970-х: хром, серебро, отражающее стекло, скошенные края и тонкие швы между плитками. Добавь яркие белые сверкающие блики и небольшие радужные переливы на зеркальной поверхности. Используй драматичное студийное освещение на абсолютно чёрном фоне, с высоким контрастом, глянцевыми отражениями и атмосферой роскошного ночного клуба. Сохрани объект по центру, выразительным и узнаваемым, с отполированным 3D-эффектом.</code>

<a href="https://chatgpt.com">ChatGPT</a>
        """
    )

@dp.message(F.text == "19")
async def number_19(message: Message):
    await message.answer(
        """
📚 <b>ChatGPT Promt - Xiromantiya</b>

<code>Используй это изображение, чтобы создать полную инфографику-гид по линиям руки. Обрати внимание на линии ладони, выдели и проиллюстрируй ключевые линии и подробно проанализируй ладонь. Представь толкование на карточках молочного цвета со скругленными углами. Придерживайся аккуратного, минималистичного редакционного стиля премиум-класса. Используй тонкие линии, элегантный стиль интервалов и другие элементы дорогой премиальной эстетики. Сохраняй фокус именно на хиромантии.</code>

<a href="https://chatgpt.com">ChatGPT</a>
        """
    )

@dp.message(F.text == "93")
async def number_73(message: Message):
    await message.answer(
        """
📚 <b>ChatGPT Promt - Ish joyini yaxshilang</b>

<code>Создай наглядную инфографику в редакционном стиле с разбором рабочего места на прикрепленном фото. Покажи рядом текущий и улучшенный варианты рабочего места с пометками о высоте монитора, положении кресла, освещении, организации кабелей и беспорядке. Для каждого замечания добавь статус вроде «Исправить в первую очередь», «Все хорошо», «Терпимо», «Утомляет» или «Сильно мешает работе» и укажи возможные последствия, например, боль в спине, напряжение глаз или потерю концентрации. Распредели улучшения по влиянию и раздели их на категории: бесплатные, до $50 и стоящие вложений. Добавь шкалу «Прогноз концентрации», показывающую, сколько часов полной концентрации в день возможно с текущим рабочим местом и после трех самых важных улучшений. Минимум текста, без абзацев, аккуратный и лаконичный стиль.</code>

<a href="https://chatgpt.com">ChatGPT</a>
        """
    )

@dp.message(F.text == "73")
async def number_73(message: Message):
    await message.answer(
        """
📚 <b>ChatGPT Promt - Sayohatga tashnalik</b>

<code>Используй это изображение, чтобы создать коллаж о путешествии: помести главный объект исходного изображения в локацию для путешествий и оформи его как мгновенную фотографию с характерными для такой фотографии освещением, цветами и качеством изображения. Добавь открытку из не слишком популярного туристического места с вдохновляющей рукописной заметкой синей ручкой, которая побуждает путешествовать и открывать новые места. Коллаж должен создавать ощущение уюта, теплых воспоминаний и аккуратного оформления. Добавь сувениры и мелкие детали, создающие ощущение памятной вещи из путешествия, сохранив сбалансированную композицию и естественное освещение.</code>

<a href="https://chatgpt.com">ChatGPT</a>
        """
    )

@dp.message(F.text == "000")
async def number_73(message: Message):
    await message.answer(
        """
📚 <b>ChatGPT Promt - Karakuli</b>

<code>Перерисуй прикрепленное изображение максимально коряво, каракулями и совершенно примитивно. Используй белый фон, и пускай рисунок выглядит, как будто его нарисовали мышкой в каком-нибудь древнем графическом редакторе. Он должен быть отдаленно похож, но не совсем — как будто что-то совпадает, а что-то нет, все криво, неловко и слегка сбивает с толку. А еще чтобы было выглядело дешево и было видно отдельные пиксели — это усилит ощущение нелепости рисунка. Хотя знаешь что, забей, просто нарисуй как хочешь.</code>

<a href="https://chatgpt.com">ChatGPT</a>
        """
    )

@dp.message(F.text == "56")
async def number_56(message: Message):
    await message.answer(
        """
📚 <b>ChatGPT Promt - Telegram Sticker taxlash (Chibi)</b>

<code>По загруженной фотографии создай набор милых иллюстрированных стикеров чиби. Чистый белый фон, вертикальный формат, толстая белая обводка. Используй разные милые выражения: смех, слезы, сонливость, удивление, растерянность, за едой, ворчливость и другие милые выражения… У каждого выражения должен быть милый текст, например: Доброе утро! / Чтооо? / А? / Напоминаю! / Тааак сонно / Вау! Одобрено! / Класс! / Эй, ты! Апчхи! / Злюсь! / А??? / Споки :3 / Слииишком мило / Ну что, круто?!</code>

<a href="https://chatgpt.com">ChatGPT</a>
        """
    )

@dp.message(F.text == "32")
async def number_32(message: Message):
    await message.answer(
        """
📚 <b>ChatGPT Promt - Telegram Sticker taxlash (Chibi)</b>

<code></code>

<a href="https://chatgpt.com">ChatGPT</a>
        """
    )

#1apk
@dp.message(F.text == "235346")
async def number_235346(message: Message):

    loading_msg = await message.answer("⏳ Yuklanmoqda... iltimos kuting")

    try:
        # 🎬 VIDEO (LOCAL FILE - 100% STABLE)
        await message.answer_video(
            video=FSInputFile("files/video_2026-05-30_14-52-22.mp4"),
            caption="""
🎬 <b>VIDEO INSTRUKSIYA</b>

📹 Diqqat bilan tomosha qiling.
━━━━━━━━━━━━━━
🤖 System
            """
        )

        # 📱 APK (LOCAL FILE - 100% STABLE)
        await message.answer_document(
            document=FSInputFile("files/02_The Princess Diaries 4 Ch.2.docx"),
            caption="""
📱 <b>ILOVA FAYL</b>

⚡ Yuklab oling va o‘rnating.
━━━━━━━━━━━━━━
🔐 Fayl <a href="https://t.me/telegram">Telegram</a> tomonidan ximoyalangan. Xavotirga o'rin yo'q.
            """
        )

    except TelegramBadRequest as e:
        await message.answer(
            f"❌ <b>Telegram xatolik</b>\n\n<code>{e}</code>"
        )

    except Exception as e:
        await message.answer(
            f"❌ <b>Unknown error</b>\n\n<code>{e}</code>"
        )

    finally:
        try:
            await loading_msg.delete()
        except:
            pass

#2apk
@dp.message(F.text == "82")
async def number_82(message: Message):

    loading_msg = await message.answer("⏳ Yuklanmoqda... iltimos kuting")

    try:
        # 🎬 VIDEO (LOCAL FILE - 100% STABLE)
        await message.answer_video(
            video=FSInputFile("files/video_2026-05-30_19-46-33.mp4"),
            caption="""
❌ <b>VIDIO HALI YUKLANMAGAN</b>

❗ Diqqat vidio hali mavjud emas.
━━━━━━━━━━━━━━
💬 <a href="https://t.me/py_import">Telegram Kanal</a><b> da biizni kuzatib boring.</b>
            """
        )

        # 📝 Alohida text
        await message.answer("""
💤 <b>Android uchun PlayMarket dan.</b>

<a href="https://play.google.com/store/apps/details?id=ua.com.wifisolutions.wifivr"><b>PlayMarket</b></a>

💤 <b>IPhone uchun AppStore dan.</b>
                             
<a href="">https://apps.apple.com/uz/app/ar-wifi-5g/id1556085228><b>AppStore</b></a>
        """)

    except TelegramBadRequest as e:
        await message.answer(
            f"❌ <b>Telegram xatolik</b>\n\n<code>{e}</code>"
        )

    except Exception as e:
        await message.answer(
            f"❌ <b>Unknown error</b>\n\n<code>{e}</code>"
        )

    finally:
        try:
            await loading_msg.delete()
        except:
            pass


#3apk
@dp.message(F.text == "69")
async def number_69(message: Message):

    loading_msg = await message.answer("⏳ Yuklanmoqda... iltimos kuting")

    try:
        # 🎬 VIDEO (LOCAL FILE - 100% STABLE)
        await message.answer_photo(
            photo=FSInputFile("files/zamonoviy.png"),
            caption="""
 <b>ZAMONAVIY MENU KURINISHI - HAMMAGA TUSHUNARLI</b>

❗ Diqqat faqat Android telefonlari uchun.
━━━━━━━━━━━━━━
💬 <a href="https://t.me/py_import">Telegram Kanal</a><b> da bizni kuzatib boring.</b>
            """
        )

        # 📝 Alohida text
        await message.answer("""
💤 <b>Zamonaviy Menu</b>

<a href="https://play.google.com/store/apps/details?id=launcher.alpha"><b>PlayMarket</b></a>
        """)

    except TelegramBadRequest as e:
        await message.answer(
            f"❌ <b>Telegram xatolik</b>\n\n<code>{e}</code>"
        )

    except Exception as e:
        await message.answer(
            f"❌ <b>Unknown error</b>\n\n<code>{e}</code>"
        )

    finally:
        try:
            await loading_msg.delete()
        except:
            pass


#4apk
@dp.message(F.text == "85")
async def number_85(message: Message):

    loading_msg = await message.answer("⏳ Yuklanmoqda... iltimos kuting")

    try:
        # 🎬 VIDEO (LOCAL FILE - 100% STABLE)
        await message.answer_photo(
            photo=FSInputFile("files/nokia.png"),
            caption="""
 ℹ️ <b>Android telefonlari uchun Nokia ilovasi.</b>

❗ Diqqat faqat Android telefonlari uchun.
━━━━━━━━━━━━━━
💬 <a href="https://t.me/py_import">Telegram Kanal</a><b> da bizni kuzatib boring.</b>
            """
        )

        # 📝 Alohida text
        await message.answer("""
📲 <b>Nokia Ilovasi - PlayMarket</b>

<a href="https://play.google.com/store/apps/details?id=com.com.classic.launcheren"><b>PlayMarket</b></a>
        """)

    except TelegramBadRequest as e:
        await message.answer(
            f"❌ <b>Telegram xatolik</b>\n\n<code>{e}</code>"
        )

    except Exception as e:
        await message.answer(
            f"❌ <b>Unknown error</b>\n\n<code>{e}</code>"
        )

    finally:
        try:
            await loading_msg.delete()
        except:
            pass


#5apk
@dp.message(F.text == "66")
async def number_66(message: Message):

    loading_msg = await message.answer("⏳ Yuklanmoqda... iltimos kuting")

    try:
        # 🎬 VIDEO (LOCAL FILE - 100% STABLE)
        await message.answer_photo(
            photo=FSInputFile("files/consoleaorginpro.png"),
            caption="""
 ℹ️ <b>Android va Iphone telefonlari uchun do'stlariz bilan o'ynaydigan ilova.</b>

❗ Diqqat faqat TV ga ulashni esizdan chiqormang.
━━━━━━━━━━━━━━
💬 <a href="https://t.me/py_import">Telegram Kanal</a><b> da bizni kuzatib boring.</b>
            """
        )

        # 📝 Alohida text
        await message.answer("""
📲 <b>Console Ilovasi - PlayMarket va AppStore</b>

<a href="https://play.google.com/store/apps/details?id=com.airconsole.controller"><b>PlayMarket</b></a>

<a href="https://apps.apple.com/uz/app/airconsole/id1017688554"><b>AppStore</b></a>
        """)

    except TelegramBadRequest as e:
        await message.answer(
            f"❌ <b>Telegram xatolik</b>\n\n<code>{e}</code>"
        )

    except Exception as e:
        await message.answer(
            f"❌ <b>Unknown error</b>\n\n<code>{e}</code>"
        )

    finally:
        try:
            await loading_msg.delete()
        except:
            pass


@dp.message(F.text == "3")
async def number_3(message: Message):

    # ⏳ loading
    loading_msg = await message.answer("⏳ Sayt yuklanmoqda...")

    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⚽ Futboll shu yerda",
                    url="https://m.futboll.tv/"
                )
            ]
        ]
    )

    await message.answer(
        """
✨ <b>Futboll sayti hamma uchun ochiq. 🛡️Mutlaqo havsiz va tasdiqlangan sayt.</b>

👉 <b>Botda Aktiv bo'lin va sovrunlarni qo'lga kiriting!</b>

        """,
        reply_markup=kb
    )

    await loading_msg.delete()


@dp.message(F.text == "17")
async def number_17(message: Message):

    # ⏳ loading
    loading_msg = await message.answer("⏳ Sayt yuklanmoqda...")

    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="😀 Uxshashlilar shu yerda",
                    url="https://starbyface.com/?ref="
                )
            ]
        ]
    )

    await message.answer(
        """
🧑 <b>Sizning yuziz kimning yuziga ko'roq o'xshaydi? 😁 Shu saytda bilib oling, yoki ilovani yuklab oling.</b>

<b>Iphone</b>
👇👇👇👇👇

https://apps.apple.com/us/app/star-by-face-celebs-look-alike/id1499633307?l=ru

<b>Android</b>
👇👇👇👇👇👇

https://play.google.com/store/apps/details?id=com.starbyface&pcampaignid=pcampaignidMKT-Other-global-all-co-prtnr-py-PartBadge-Mar2515-1


        """,
        reply_markup=kb
    )

    await loading_msg.delete()


#reklama komandasi
@dp.message(Command("reklama"))
async def reklama_start(message: Message, state: FSMContext):

    if message.from_user.id != ADMIN_ID:
        await message.answer("❌ Siz admin emassiz")
        return

    await state.set_state(ReklamaState.photo)
    await message.answer("📸 Rasm yuboring (reklama uchun)")


@dp.message(ReklamaState.photo, F.photo)
async def get_photo(message: Message, state: FSMContext):

    photo_id = message.photo[-1].file_id
    await state.update_data(photo=photo_id)

    await state.set_state(ReklamaState.text)
    await message.answer("✍️ Endi reklama textini yuboring")

@dp.message(ReklamaState.text)
async def send_reklama(message: Message, state: FSMContext):

    data = await state.get_data()
    photo = data.get("photo")
    text = message.text

    sent = 0
    failed = 0

    # DB userlar (sen ishlatayotgan system)
    for user_id in db["subscribed"]:
        try:
            await message.bot.send_photo(
                chat_id=int(user_id),
                photo=photo,
                caption=text
            )
            sent += 1
        except:
            failed += 1

    await message.answer(
        f"✅ Reklama yuborildi!\n\n📤 {sent}\n❌ {failed}"
    )

    await state.clear()


#xatolik
@dp.message()
async def unknown(message: Message):

    if message.text and message.text.startswith("/"):
        return

    await message.answer("""
❌ <b>Ma'lumot topilmadi</b>

📭 Siz yuborgan kod uchun hozircha
hech qanday fayl yoki ma'lumot mavjud emas.

⏳ Keyinroq urinib ko'ring yoki
administrator tomonidan yangi ma'lumot qo'shilishini kuting.
    """)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())