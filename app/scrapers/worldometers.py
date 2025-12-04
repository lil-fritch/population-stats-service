from bs4 import BeautifulSoup
from app.scrapers.base import BaseScraper

class WorldometersScraper(BaseScraper):
    async def scrape(self):
        print(f"Scraping URL: {self.url}")
        html = await self._fetch_html()
        soup = BeautifulSoup(html, 'html.parser')
        
        data = []
        
        table = soup.find('table')
        
        if not table:
            print("ERROR: Could not find any table on Worldometers page")
            return []

        tbody = table.find('tbody')
        if not tbody:
            rows = table.find_all('tr')
        else:
            rows = tbody.find_all('tr')

        print(f"DEBUG: Found {len(rows)} rows.")
        
        for index, row in enumerate(rows):
            cols = row.find_all('td')
            
            if len(cols) < 3:
                continue

            try:
                country_name = cols[1].get_text(strip=True)
                
                pop_text = cols[2].get_text(strip=True)
                clean_pop = pop_text.replace(',', '').replace('\xa0', '').strip()
                
                if not clean_pop.isdigit():
                    continue
                    
                population = int(clean_pop)

                if country_name and population > 0:
                    data.append({
                        "name": country_name,
                        "region": None,
                        "population": population,
                        "source": "worldometers"
                    })
            
            except Exception as e:
                print(f"Error parsing row {index}: {e}")
                continue

        print(f"DEBUG: Successfully parsed {len(data)} countries from Worldometers.")
        return data