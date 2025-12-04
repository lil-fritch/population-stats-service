from sqlalchemy import text, delete, select
from sqlalchemy.dialects.postgresql import insert
from app.db import get_db_session
from app.models import PopulationRecord

class PopulationManager:
    
    async def _get_known_regions(self) -> dict:
        mapping = {}
        async for session in get_db_session():
            stmt = select(PopulationRecord.country_name, PopulationRecord.region)\
                .where(PopulationRecord.region != 'Unknown')\
                .distinct()
            result = await session.execute(stmt)
            for row in result:
                mapping[row.country_name] = row.region
            return mapping
        return mapping

    async def save_countries(self, data: list):
        if not data:
            return

        source = data[0]['source']
        
        known_regions = await self._get_known_regions()

        records_to_insert = []
        for item in data:
            region = item.get('region')
            name = item['name']
            
            if not region:
                region = known_regions.get(name, "Unknown")
            
            records_to_insert.append({
                "country_name": name,
                "region": region,
                "population": item['population'],
                "source": item['source']
            })
        
        async for session in get_db_session():
            async with session.begin():
                await session.execute(delete(PopulationRecord).where(PopulationRecord.source == source))
                await session.execute(insert(PopulationRecord), records_to_insert)
                
        print(f"Saved {len(data)} records from source '{source}'.")

    async def get_aggregated_report(self, source_name: str):
        sql_query = text("""
            WITH region_stats AS (
                SELECT 
                    region,
                    country_name as name,
                    population,
                    SUM(population) OVER (PARTITION BY region) as total_pop,
                    ROW_NUMBER() OVER (PARTITION BY region ORDER BY population DESC) as rn_max,
                    ROW_NUMBER() OVER (PARTITION BY region ORDER BY population ASC) as rn_min
                FROM population_stats
                WHERE source = :source_name
            )
            SELECT 
                t1.region,
                t1.total_pop,
                t1.name as max_name,
                t1.population as max_pop,
                t2.name as min_name,
                t2.population as min_pop
            FROM region_stats t1
            JOIN region_stats t2 ON t1.region = t2.region
            WHERE t1.rn_max = 1 AND t2.rn_min = 1
            ORDER BY t1.total_pop DESC;
        """)

        async for session in get_db_session():
            result = await session.execute(sql_query, {"source_name": source_name})
            return result.fetchall()