from .base import BaseAdapter
from .common import upcoming_quarter_end

class Adapter(BaseAdapter):
    def match(self, coin: dict) -> bool:
        # CoinGecko id 'okb', symbol 'okb'
        return (coin.get('id') == 'okb' or coin.get('symbol','').lower() == 'okb')

    def describe(self, coin: dict) -> dict:
        return {
            'coin_id': coin.get('id'),
            'symbol': coin.get('symbol'),
            'name': coin.get('name'),
            'mechanism': 'buyback & burn (quarterly pattern)',
            'next_scheduled_date': upcoming_quarter_end(),
            'est_amount_native': None,
            'est_percent_of_supply': None,
            'notes': 'OKX historically performs quarterly buyback & burns; volumes are discretionary and announced after the fact.',
            'sources': [
                'https://www.okx.com/okb',
                'https://www.okx.com/help/okb-buy-back-and-burn-program'
            ]
        }
