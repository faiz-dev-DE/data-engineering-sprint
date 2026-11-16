import requests
import pandas as pd

# Construct the CoinGecko markets endpoint for the top 5 coins
base = "https://api." + "coingecko.com"
endpoint = "/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=5&page=1"
full_url = base + endpoint

try:
    res = requests.get(full_url)
    
    if res.status_code == 200:
        # 1. Convert the raw API response into a list of dictionaries
        raw_data = res.json()
        
        # 2. Load the JSON array straight into a Pandas DataFrame
        df = pd.DataFrame(raw_data) 
        # --- WRITE YOUR PANDAS COLUMN SELECTION CODE HERE ---
        data = df[["id","symbol","current_price","market_cap"]]
        print(f"filtered data:{data}")
    else:
        print(f"API Error: Status {res.status_code}")
except Exception as e:
    print(f"Pipeline Error: {e}")

