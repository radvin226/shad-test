import asyncio
from radvinshad import Client

TARGET_USER = "u0EbHj0ff463ce9240dc2196620aec3c"
REPLY_TEXT = "این پیام توسط بات ارسال شده است."

app = Client("bot_session")
notified = set()  # کاربرهایی که قبلاً پیام گرفتن


@app.on_message()
async def handle(event):
    sender = getattr(event, "author_guid", None) or getattr(event, "object_guid", None)
    if sender != TARGET_USER:
        return

    if TARGET_USER in notified:
        return

    notified.add(TARGET_USER)
    await app.send_message(TARGET_USER, REPLY_TEXT)


async def main():
    async with app:
        print("بات روشن شد...")
        await asyncio.Event().wait()  # نگه داشتن بات در حال اجرا


asyncio.run(main())