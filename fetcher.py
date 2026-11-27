import asyncio
from curl_cffi.requests import AsyncSession

class Actions:
    def __init__(self) -> None:
        self.session = None

    async def __aenter__(self):
        self.session = AsyncSession(impersonate="chrome131")
        return self

    async def __aexit__(self, exc_type, exc_value, exc_traceback):
        if self.session:
            await self.session.close()

    async def live_fetch(self):
        url = "https://api.dimap.live/api/news"

        try:
            while True:
                response = await self.session.get(
                    url,
                    headers={
                        "accept": "*/*",
                        "origin": "https://dimap.live",
                        "referer": "https://dimap.live/",
                        "cache-control": "no-cache",
                        "pragma": "no-cache",
                    },
                    timeout=10,
                )

                response.raise_for_status()
                yield response.json()

                await asyncio.sleep(5)

        except Exception as e:
            print(f"Live fetch error: {e}")
