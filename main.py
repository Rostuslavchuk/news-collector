import json
from fetcher import Actions
import asyncio
from parser import parse_message
from collections import deque


async def producer(queue, actions):
    seen_ids = set()

    async for news in actions.live_fetch():
        for item in news:
            try:
                unique_key = f"{item.get('channel')}_{item.get('textPlain')}"
                if unique_key in seen_ids:
                    continue
                seen_ids.add(unique_key)
                await queue.put(item)

            except ValueError:
                continue


def _write_messages_sync(filepath, message):
    with open(filepath, "a", encoding="utf-8") as f:
        line = json.dumps(message.model_dump(mode="json"), ensure_ascii=False) + "\n"
        f.write(line)
        f.flush()


async def worker(queue, file_lock, filepath="./news.jsonl"):
    while True:
        new = await queue.get()
        try:
            message = parse_message(new)
            async with file_lock:
                await asyncio.to_thread(_write_messages_sync, filepath, message)

        except Exception as e:
            print(f"Помилка у воркері: {e}")
        finally:
            queue.task_done()


async def main():
    async with Actions() as a:
        file_lock = asyncio.Lock()
        queue = asyncio.Queue()

        asyncio.create_task(producer(queue, a))

        workers = [asyncio.create_task(worker(queue, file_lock)) for _ in range(3)]

        await asyncio.gather(*workers)


asyncio.run(main())
