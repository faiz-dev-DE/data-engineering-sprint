import requests
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from datetime import datetime

# 1. EXTRACT: Fetch live market data from the web
base = "https://api." + "coingecko.com"
endpoint = "/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=5&page=1"
full_url = base + endpoint

try:
    print("Fetching live market data...")
    res = requests.get(full_url, timeout=10)
    res.raise_for_status()
    raw_data = res.json()

    # 2. TRANSFORM: Clean and structure with Pandas
    df = pd.DataFrame(raw_data)
    clean_df = df[["id", "symbol", "current_price", "market_cap"]].copy()
    
    # Add an ingestion timestamp column (Crucial Data Engineering best practice!)
    clean_df["ingested_at"] = datetime.now()

    # 3. LOAD: Push directly into your local PostgreSQL database
    # Connection string format: postgresql://user:password@host:port/database
    db_url = "postgresql+psycopg://postgres:faizan%4014941@localhost:5432/postgres"

    parsed_url = make_url(db_url)

    print("Driver:", parsed_url.drivername)
    print("Host:", repr(parsed_url.host))
    print("Port:", parsed_url.port)
    engine = create_engine(db_url)

    # Write the entire DataFrame to a Postgres table automatically
    clean_df.to_sql("live_crypto_prices", engine, if_exists="append", index=False)
    
    print("Success! Live crypto market data loaded into PostgreSQL.")

except Exception as e:
    print(f"Pipeline Failed: {e}")
