from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message, BufferedInputFile

from utils.montage_service import okak

import traceback

router = Router()


@router.message(Command('okak'))
async def okak_message(message: Message) -> None:
    params = {
        'text': message.reply_to_message.text,
        'text_position': "center",
        'text_size': 50,
        'fps': 30,
    }

    try:
        gif_buffer = await okak.create_gif_in_memory(**params)

        await message.answer_sticker(
            BufferedInputFile(gif_buffer.getvalue(), filename='okak.webm')
        )


    except Exception as e:
        traceback.print_exc()
