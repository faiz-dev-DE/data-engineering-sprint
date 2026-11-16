import requests

# Construct the full API endpoint path to bypass URL truncation
base = "https://api." + "coingecko.com"
endpoint = "/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
full_url = base + endpoint

try:
    res = requests.get(full_url)
    
    if res.status_code == 200:
        data = res.json()
        
        # 📝 YOUR TASK: Extract and print the live Bitcoin USD price
        # (Hint: The dictionary structure is {"bitcoin": {"usd": 90000}})
        btc_price = data["bitcoin"]["usd"]
        print(f"Live Bitcoin Price: ${btc_price}")
        
    else:
        print(f"Server returned status code: {res.status_code}")
except Exception as e:
    print(f"Network error: {e}")

