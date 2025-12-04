import sys
import asyncio
from colorama import init, Fore, Style

from app.config import settings
from app.db import init_db, engine
from app.scrapers import get_scraper, get_source_name
from app.manager import PopulationManager

init(autoreset=True, strip=False)

async def run_get_data():
    print(f"{Fore.CYAN}>>> Getting data from: {Style.BRIGHT}{settings.SOURCE_URL}")
    
    try:
        scraper = get_scraper(settings.SOURCE_URL)
    except ValueError as e:
        print(f"{Fore.RED}Error: {e}")
        return

    data = await scraper.scrape()
    if not data:
        print(f"{Fore.YELLOW}No data found or parsing failed.")
        return
    
    print(f"{Fore.GREEN}Found {len(data)} countries. Saving to DB...")

    manager = PopulationManager()
    await manager.save_countries(data)
    print(f"{Fore.GREEN}{Style.BRIGHT}Done successfully.")

async def run_print_data():
    current_source = get_source_name(settings.SOURCE_URL)
    print(f"{Fore.CYAN}>>> Generating report for source: {Style.BRIGHT}{current_source}...\n")    
    
    manager = PopulationManager()
    rows = await manager.get_aggregated_report(current_source)
    
    if not rows:
            print(f"{Fore.RED}No data in database for source '{current_source}'. Please run 'get_data' first.")
            return

    for row in rows:
        print(f"{Fore.BLACK}{Style.BRIGHT}" + "-" * 50) 
        print(f"Region: {Fore.MAGENTA}{Style.BRIGHT}{row.region}")
        print(f"Total population: {Fore.YELLOW}{row.total_pop:,}".replace(',', ' '))
        print(f"Largest country:  {Fore.CYAN}{row.max_name}{Style.RESET_ALL} ({Fore.YELLOW}{row.max_pop:,}".replace(',', ' ') + ")")
        print(f"Smallest country: {Fore.CYAN}{row.min_name}{Style.RESET_ALL} ({Fore.YELLOW}{row.min_pop:,}".replace(',', ' ') + ")")
    print(f"{Fore.BLACK}{Style.BRIGHT}" + "-" * 50)

async def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Usage: python -m app.main [get_data|print_data]")
        return

    command = sys.argv[1]

    await init_db()

    if command == "get_data":
        await run_get_data()
    elif command == "print_data":
        await run_print_data()
    else:
        print(f"{Fore.RED}Unknown command: {command}")
    
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())