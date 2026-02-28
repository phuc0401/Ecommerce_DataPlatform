import requests

BASE_URL = "https://api.ebay.com/buy/browse/v1/item_summary/search"
KEYWORD = "laptop"
LIMIT = 50

headers = {
    "Authorization": "Bearer YOUR_ACCESS_TOKEN",
    "Content-Type": "application/json"
}

params = {
    "q": KEYWORD,
    "limit": LIMIT
}

response = requests.get(BASE_URL, headers=headers, params=params, timeout=10)
print(response.json())
