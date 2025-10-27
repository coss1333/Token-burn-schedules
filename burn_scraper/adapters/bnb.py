from .base import BaseAdapter
from .common import upcoming_quarter_end

class Adapter(BaseAdapter):
    def match(self, coin: dict) -> bool:
        # CoinGecko id 'binancecoin', symbol 'bnb'
        return (coin.get('id') == 'binancecoin' or coin.get('symbol','').lower() == 'bnb')

    def describe(self, coin: dict) -> dict:
        return {
            'coin_id': coin.get('id'),
            'symbol': coin.get('symbol'),
            'name': coin.get('name'),
            'mechanism': 'quarterly auto-burn',
            'next_scheduled_date': upcoming_quarter_end(),
            'est_amount_native': None,  # unknown until quarter end (depends on formula and BNB price/blocks)
            'est_percent_of_supply': None,
            'notes': 'BNB auto-burn occurs roughly at each quarter end. Exact amount depends on on-chain formula and BNB price; not pre-announced.',
            'sources': [
                'https://www.bnbchain.org/en/blog/bnb-auto-burn/',
                'https://www.binance.com/en/support/announcement'  # announcements for completed burns
            ]
        }
