import asyncio

from utils.bot_service import bs
from app.handlers import router


async def main() -> None:
    await asyncio.gather(
        run_bot(),
        # run_server()
    )


async def run_bot() -> None:
    try:
        bs.dispatcher.include_router(router)
        # dp.include_router(state_router)
        await bs.dispatcher.start_polling(bs.bot)
    except KeyboardInterrupt:
        await bs.bot.close()


if __name__ == '__main__':
    asyncio.run(main())
