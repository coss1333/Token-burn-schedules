import requests
from .base import BaseAdapter, safe_float

SHIBBURN_30D = 'https://api.shibburn.io/v1/records/30d'  # community API (subject to change)

class Adapter(BaseAdapter):
    def match(self, coin: dict) -> bool:
        return (coin.get('id') == 'shiba-inu' or coin.get('symbol','').lower() == 'shib')

    def describe(self, coin: dict) -> dict:
        est_amount_native = None
        est_pct = None
        notes = 'Community-driven burns; not scheduled. 30d burn stats shown if API reachable.'
        sources = ['https://shibburn.com/']
        try:
            r = requests.get(SHIBBURN_30D, timeout=15)
            if r.ok:
                data = r.json() or {}
                # many community APIs return strings
                burned = data.get('totalBurned') or data.get('total_burned')
                supply = data.get('circulatingSupply') or data.get('circulating_supply')
                est_amount_native = safe_float(burned)
                circ = safe_float(supply)
                if est_amount_native is not None and circ:
                    est_pct = (est_amount_native / circ) * 100.0
                sources.append(SHIBBURN_30D)
        except Exception:
            pass

        return {
            'coin_id': coin.get('id'),
            'symbol': coin.get('symbol'),
            'name': coin.get('name'),
            'mechanism': 'community burns',
            'next_scheduled_date': None,
            'est_amount_native': est_amount_native,
            'est_percent_of_supply': est_pct,
            'notes': notes,
            'sources': sources
        }
