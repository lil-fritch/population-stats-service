from datetime import datetime
from sqlalchemy import String, BigInteger, DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class PopulationRecord(Base):
    __tablename__ = "population_stats"

    id: Mapped[int] = mapped_column(primary_key=True)
    
    country_name: Mapped[str] = mapped_column(String(150), index=True)
    
    region: Mapped[str] = mapped_column(String(100), index=True)
    
    population: Mapped[int] = mapped_column(BigInteger)
    
    source: Mapped[str] = mapped_column(String(50), index=True)
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now()
    )

    def __repr__(self):
        return f"<Record(country='{self.country_name}', region='{self.region}', pop={self.population})>"