import requests
import time
# Construct an intentionally broken endpoint URL that returns a 404 error
base = "https://api." + "coingecko.com"
broken_endpoint = "/api/v3/invalid_endpoint_test"
full_url = base + broken_endpoint

# 📝 YOUR TASK:

try: 
        res = requests.get(full_url, timeout=5)
        res.raise_for_status()
except requests.exceptions.HTTPError as err:
        print(f"Caught Expected HTTP Error!:{err}")



