from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    user_name = message.from_user.full_name
    await message.answer(f"Hi {user_name}")
