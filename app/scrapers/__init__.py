from app.scrapers.wiki import WikipediaScraper
from app.scrapers.statstimes import StatisticsTimesScraper
from app.scrapers.worldometers import WorldometersScraper

def get_scraper(url: str):
    if "wikipedia.org" in url:
        return WikipediaScraper(url)
    elif "statisticstimes.com" in url:
        return StatisticsTimesScraper(url)
    elif "worldometers.info" in url: 
        return WorldometersScraper(url)
    else:
        raise ValueError(f"No scraper found for URL: {url}")

def get_source_name(url: str) -> str:
    if "wikipedia.org" in url:
        return "wikipedia"
    elif "statisticstimes.com" in url:
        return "statstimes"
    elif "worldometers.info" in url:
        return "worldometers"
    return "unknown"