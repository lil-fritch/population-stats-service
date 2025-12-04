import aiohttp
from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseScraper(ABC):
    def __init__(self, url: str):
        self.url = url

    async def _fetch_html(self) -> str:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(self.url, headers=headers) as response:
                    response.raise_for_status()
                    return await response.text()

    @abstractmethod
    async def scrape(self) -> List[Dict[str, Any]]:
        """
        Main method. Should return a list of dictionaries:
        [{'name': '...', 'region': '...', 'population': 100, 'source': '...'}]
        """
        pass