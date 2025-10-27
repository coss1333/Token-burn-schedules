import requests
from .base import BaseAdapter, safe_float

ULTRASOUND_30D = 'https://ultrasound.money/api/fees/aggregate?span=month'

class Adapter(BaseAdapter):
    def match(self, coin: dict) -> bool:
        return (coin.get('id') == 'ethereum' or coin.get('symbol','').lower() == 'eth')

    def describe(self, coin: dict) -> dict:
        est_amount_native = None
        est_pct = None
        notes = 'EIP-1559 ongoing burn; not scheduled. Estimates below reflect recent 30d burns if endpoint reachable.'
        sources = ['https://ultrasound.money/']
        try:
            r = requests.get(ULTRASOUND_30D, timeout=15)
            if r.ok:
                data = r.json() or {}
                burned_eth = safe_float(data.get('burned'))
                supply = None
                # try to fetch current total supply via another endpoint (best-effort)
                try:
                    supply_r = requests.get('https://ultrasound.money/api/ether/supply', timeout=10)
                    if supply_r.ok:
                        supply = safe_float(supply_r.json())
                except Exception:
                    pass
                est_amount_native = burned_eth
                if burned_eth is not None and supply:
                    est_pct = (burned_eth / supply) * 100.0
                sources.extend(['https://ultrasound.money/api/fees/aggregate?span=month',
                                'https://ultrasound.money/api/ether/supply'])
        except Exception:
            pass

        return {
            'coin_id': coin.get('id'),
            'symbol': coin.get('symbol'),
            'name': coin.get('name'),
            'mechanism': 'EIP-1559 ongoing',
            'next_scheduled_date': None,
            'est_amount_native': est_amount_native,
            'est_percent_of_supply': est_pct,
            'notes': notes,
            'sources': sources
        }
