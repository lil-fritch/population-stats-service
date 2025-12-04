from bs4 import BeautifulSoup
from app.scrapers.base import BaseScraper

class StatisticsTimesScraper(BaseScraper):
    async def scrape(self):
        print(f"Scraping URL: {self.url}")
        html = await self._fetch_html()
        soup = BeautifulSoup(html, 'html.parser')
        
        data = []
        
        table = soup.find('table', {'id': 'table_id'})
        
        if not table:
            print("ERROR: Could not find table with id 'table_id'")
            return []

        tbody = table.find('tbody')
        if not tbody:
            rows = table.find_all('tr')
        else:
            rows = tbody.find_all('tr')

        print(f"DEBUG: Found {len(rows)} rows.")
        
        for index, row in enumerate(rows):
            if row.get('class') and 'headings' in row.get('class'):
                continue

            cols = row.find_all('td')
            
            if len(cols) < 5:
                continue

            try:
                country_name = cols[0].get_text(strip=True)
                
                pop_text = cols[1].get_text(strip=True)
                clean_pop = pop_text.replace(',', '').replace('\xa0', '').strip()
                
                region = cols[-1].get_text(strip=True)

                if not clean_pop.isdigit():
                    print(f"DEBUG: Row {index} skipped. Pop is '{clean_pop}'. Name: {country_name}")
                    continue
                
                population = int(clean_pop)

                if country_name.lower() == 'world':
                    continue

                if country_name and region and population > 0:
                    data.append({
                        "name": country_name,
                        "region": region,
                        "population": population,
                        "source": "statstimes"
                    })
            
            except Exception as e:
                print(f"Error parsing row {index}: {e}")
                continue

        print(f"DEBUG: Successfully parsed {len(data)} countries from StatisticsTimes.")
        return data