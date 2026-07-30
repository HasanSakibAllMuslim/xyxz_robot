import asyncio

from aiogram import Bot, Dispatcher
from aiogram.types import Message

from config import BOT_TOKEN, ADMIN_ID

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

# RAM mapping (Database নয়)
message_map = {}


@dp.message()
async def all_messages(message: Message):
    # ========= ADMIN =========
    if message.from_user.id == ADMIN_ID:

        if not message.reply_to_message:
            return

        reply_msg_id = message.reply_to_message.message_id

        if reply_msg_id not in message_map:
            print("User not found.")
            return

        user_id = message_map[reply_msg_id]

        # TEXT
        if message.text:
            await bot.send_message(user_id, message.text)

        # PHOTO
        elif message.photo:
            await bot.send_photo(
                user_id,
                message.photo[-1].file_id,
                caption=message.caption
            )

        # VIDEO
        elif message.video:
            await bot.send_video(
                user_id,
                message.video.file_id,
                caption=message.caption
            )

        # DOCUMENT
        elif message.document:
            await bot.send_document(
                user_id,
                message.document.file_id,
                caption=message.caption
            )

        # VOICE
        elif message.voice:
            await bot.send_voice(
                user_id,
                message.voice.file_id,
                caption=message.caption
            )

        # STICKER
        elif message.sticker:
            await bot.send_sticker(
                user_id,
                message.sticker.file_id
            )

        print(f"Reply sent -> {user_id}")
        return

    # ========= USER =========

    print(f"User message from {message.from_user.id}")

    forwarded = await bot.forward_message(
        chat_id=ADMIN_ID,
        from_chat_id=message.chat.id,
        message_id=message.message_id,
    )

    message_map[forwarded.message_id] = message.chat.id

    print(
        f"Forwarded -> "
        f"user={message.chat.id}, "
        f"forwarded_msg={forwarded.message_id}"
    )


async def main():

    me = await bot.get_me()

    print("=" * 40)
    print(f"Logged in as @{me.username}")
    print(f"Admin ID : {ADMIN_ID}")
    print("=" * 40)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())