import re
from bs4 import BeautifulSoup
from app.scrapers.base import BaseScraper

class WikipediaScraper(BaseScraper):
    async def scrape(self):
        print(f"Scraping URL: {self.url}")
        html = await self._fetch_html()
        soup = BeautifulSoup(html, 'html.parser')
        
        data = []
        
        target_table = soup.find('table', {'class': 'wikitable'})
        
        if not target_table:
            print("ERROR: Could not find table")
            return []

        rows = target_table.find_all('tr')
        print(f"DEBUG: Found {len(rows)} rows.")
        
        for index, row in enumerate(rows):
            cols = row.find_all(['td', 'th'])
            
            if len(cols) < 5:
                continue

            try:
                raw_name = cols[0].get_text(strip=True)
                
                if "Location" in raw_name or "World" in raw_name:
                    continue
                    
                country_name = re.sub(r'\[.*?\]', '', raw_name).strip()

                region = cols[4].get_text(strip=True)

                pop_text = cols[2].get_text(strip=True)
                
                clean_pop = pop_text.replace(',', '').replace('\xa0', '').strip()
                
                if not clean_pop.isdigit():
                    print(f"DEBUG: Row {index} skipped. Not a digit: '{clean_pop}'")
                    continue
                    
                population = int(clean_pop)

                if country_name and region and population > 0:
                    data.append({
                        "name": country_name,
                        "region": region,
                        "population": population,
                        "source": "wikipedia"
                    })
            
            except Exception as e:
                print(f"Error parsing row {index}: {e}")
                continue

        print(f"DEBUG: Successfully parsed {len(data)} countries.")
        return data