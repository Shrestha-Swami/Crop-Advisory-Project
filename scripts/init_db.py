import os
from core.db.database import engine
from core.models import (
    DimCrop, DimCropAdditional, DimLocation, DimSoil, DimWeather, DimMarket,
    DimWater, DimPest, DimInfrastructure, DimTime,
    FactCropProduction, FactInfrastructureUtilization, FactMarketAnalysis,
    FactPestImpact, FactWaterUsage
    # Omit PestWeatherAdvisoryFact if not defined yet
)
from core.db.base import Base

if __name__ == "__main__":
    db_path = "data/crop_advisory.db"
    if os.path.exists(db_path):
        os.remove(db_path)
        print("Old database removed.")

    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")
