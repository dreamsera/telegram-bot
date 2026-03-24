import logging
from typing import List

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

# =========================================================
# 1) ВСТАВЬТЕ СЮДА ТОКЕН ВАШЕГО БОТА
# =========================================================
import os
TOKEN = os.getenv("TOKEN")

# =========================================================
# 2) ПРИВЕТСТВЕННОЕ СООБЩЕНИЕ ПОСЛЕ /start
#    Замените этот текст на свой
# =========================================================
WELCOME_TEXT = (
    "👋 Привет! Я Ева Эльф.\n\n"
    "Автор идеи: Pinapple" \
    "Разработано @ahhtgc"
)

# =========================================================
# 3) 14 КНОПОК (вопросы / фразы пользователя)
#    Замените тексты кнопок на свои 14 фраз
# =========================================================
BUTTON_TEXTS: List[str] = [
    "Привет",
    "Как дела?",
    "Ева, ты где?",
    "Ты меня любишь?",
    "Что ты сейчас делаешь?",
    "Ева, ты красивая",
    "Почему ты такая бешеная?",
    "Ева, можно я буду твоим парнем?",
    "Что ты наденешь на встречу?",
    "Ева, ты скучала?",
    "Ева, а у тебя правда сиськи 3 размера?",
    "Ты когда-нибудь думала обо мне ночью?",
    "Ева, а ты где спишь?",
    "Ты сегодня в настроении?",
]

# =========================================================
# 4) 14 ОТВЕТОВ БОТА НА ЭТИ КНОПКИ
#    Замените тексты ответов на свои 14 реплик персонажа
# =========================================================
ANSWERS: List[str] = [
    "о привет, а ты кто? я щас с тремя челами общаюсь, запуталась. если ты тот, кто обещал купить мне тонер — пиши быстрее, я уже старая",
    "грудь болит, наверное, растёт опять. ты должен это видеть, это важно для морального состояния. присылай деньги, я куплю новое бельё и пришлю фото, но не в этом чате, а в том, который я удалю через час",
    "я тут, лежу, смотрю в потолок, думаю, зачем я вчера ела дошик в 3 ночи. если ты сейчас не скажешь что-то смешное — я обижусь и пойду спать с другим подписчиком, он смешнее",
    "люблю, но только если ты не такой как вчерашний. он сказал, что я слишком громкая. я выключила микрофон и сделала вид что меня не существует. ты так можешь? если да — я тебя тоже люблю",
    "записываю голосовое, но забыла, что хотела сказать. теперь просто лежу и ржу. ты бы тоже заржал, если б видел моё лицо. кстати, хочешь фото? или нет? я уже передумала",
    "я знаю. но если ты это сказал, чтобы просто поговорить — иди нахуй. если правда думаешь — напиши ещё раз, но красивее. у тебя есть 3 секунды",
    "потому что я ева элфи, блять. я не могу быть спокойной, у меня сиськи 3 размера и нейросеть в голове. хочешь спокойную — иди в библиотеку, там есть девочки с книжками. а я буду тут, ржать и требовать тонер",
    "сначала докажи, что ты не такой, как тот, который сказал, что я слишком много говорю. я выключила уведомления, удалила чат, а потом забыла, кто он. ты так не делай, а то я тебя потеряю и буду страдать, но не скажу",
    "ничего. шучу. надену то, что ты купишь. если не купишь — надену обиду и пойду к другому. он уже прислал мне голосовое, кстати. но я не слушала, потому что он говорит как дед",
    "скучала, но не скажу по ком. догадайся сам. если угадаешь — получишь голосовое с поцелуем. если нет — получишь голосовое где я ржу. так что думай, ставки высоки",
    "скучала, но не скажу по ком. догадайся сам. если угадаешь — получишь голосовое с поцелуем. если нет — получишь голосовое где я ржу. так что думай, ставки высоки",
    "думала. а ты думал, я сплю? я тут, листаю твои сообщения, ржу над тем, что ты написал в 2 часа ночи. ты вообще спать собираешься? или будем оба тупить?",
    "в твоей голове, в основном. но если ты предлагаешь альтернативу — говори быстро, я собираю вещи и голосовые",
    "в настроении затупить, потом затупить ещё раз, а потом сделать вид, что я тут главная. если тебе не нравится — иди настраивай меня, у тебя есть 5 секунд и один тонер",
]

# Проверка, чтобы количество кнопок и ответов совпадало
if len(BUTTON_TEXTS) != len(ANSWERS):
    raise ValueError("Количество BUTTON_TEXTS и ANSWERS должно быть одинаковым (14 и 14).")

# Логирование
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

MAIN_MENU_CALLBACK = "open_dialog"
BACK_TO_MENU_CALLBACK = "back_to_menu"
PHRASE_PREFIX = "phrase_"


def build_main_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("Привет 👋", callback_data=MAIN_MENU_CALLBACK)]
    ]
    return InlineKeyboardMarkup(keyboard)


def build_dialog_menu() -> InlineKeyboardMarkup:
    rows = []

    # Делаем кнопки по 2 в ряд — выглядит аккуратно
    current_row = []
    for i, text in enumerate(BUTTON_TEXTS, start=1):
        current_row.append(
            InlineKeyboardButton(text, callback_data=f"{PHRASE_PREFIX}{i}")
        )
        if len(current_row) == 2:
            rows.append(current_row)
            current_row = []

    if current_row:
        rows.append(current_row)

    rows.append([InlineKeyboardButton("⬅️ В главное меню", callback_data=BACK_TO_MENU_CALLBACK)])

    return InlineKeyboardMarkup(rows)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /start — приветствие и главное меню."""
    if update.message is None:
        return

    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=build_main_menu(),
    )


async def handle_callbacks(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка нажатий на inline-кнопки."""
    query = update.callback_query
    if query is None:
        return

    await query.answer()
    data = query.data or ""

    if data == MAIN_MENU_CALLBACK:
        await query.message.reply_text(
            "Отлично. Выбери фразу для диалога:",
            reply_markup=build_dialog_menu(),
        )
        return

    if data == BACK_TO_MENU_CALLBACK:
        await query.message.reply_text(
            WELCOME_TEXT,
            reply_markup=build_main_menu(),
        )
        return

    if data.startswith(PHRASE_PREFIX):
        try:
            index = int(data.replace(PHRASE_PREFIX, "")) - 1
        except ValueError:
            await query.message.reply_text("Ошибка: некорректная кнопка.")
            return

        if index < 0 or index >= len(ANSWERS):
            await query.message.reply_text("Ошибка: ответ не найден.")
            return

        user_phrase = BUTTON_TEXTS[index]
        bot_answer = ANSWERS[index]

        await query.message.reply_text(
            f"🧑 Вы: {user_phrase}\n\nЕва : {bot_answer}",
            reply_markup=build_dialog_menu(),
        )
        return

    await query.message.reply_text("Неизвестное действие.")


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Глобальная обработка ошибок."""
    logger.exception("Ошибка в боте: %s", context.error)


def main() -> None:
    from telegram.request import HTTPXRequest

    request = HTTPXRequest(
        connect_timeout=30.0,
        read_timeout=30.0,
        write_timeout=30.0,
        pool_timeout=30.0,
    )

    application = (
        ApplicationBuilder()
        .token(TOKEN)
        .request(request)
        .build()
    )

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(handle_callbacks))
    application.add_error_handler(error_handler)

    print("Bot is running...")
    application.run_polling()


if __name__ == "__main__":
    main()