import requests

BASE = 'https://api.coingecko.com/api/v3'

def top_coins(limit=50, vs_currency='usd'):
    r = requests.get(f'{BASE}/coins/markets', params={
        'vs_currency': vs_currency,
        'order': 'market_cap_desc',
        'per_page': limit,
        'page': 1,
        'sparkline': 'false'
    }, timeout=20)
    r.raise_for_status()
    return r.json()
