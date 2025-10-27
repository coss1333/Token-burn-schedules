import argparse, os, json, csv, importlib
from .coingecko import top_coins

ADAPTERS = [
    'burn_scraper.adapters.bnb',
    'burn_scraper.adapters.okb',
    'burn_scraper.adapters.eth',
    'burn_scraper.adapters.shib',
]

def load_adapters():
    loaded = []
    for path in ADAPTERS:
        mod = importlib.import_module(path)
        loaded.append(mod.Adapter())
    return loaded

def choose_adapter(coin, adapters):
    for a in adapters:
        try:
            if a.match(coin):
                return a
        except Exception:
            continue
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--limit', type=int, default=50, help='Top N by market cap (CoinGecko)')
    ap.add_argument('--out', type=str, default='out', help='Output folder')
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)

    coins = top_coins(limit=args.limit)
    adapters = load_adapters()
    rows = []

    for c in coins:
        adapter = choose_adapter(c, adapters)
        if adapter:
            desc = adapter.describe(c)
        else:
            desc = {
                'coin_id': c.get('id'),
                'symbol': c.get('symbol'),
                'name': c.get('name'),
                'mechanism': 'unscheduled/unknown',
                'next_scheduled_date': None,
                'est_amount_native': None,
                'est_percent_of_supply': None,
                'notes': 'No predictable burn schedule detected by default adapters.',
                'sources': []
            }
        rows.append(desc)

    # JSON
    json_path = os.path.join(args.out, 'burn_schedules.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)

    # CSV
    csv_path = os.path.join(args.out, 'burn_schedules.csv')
    cols = ['coin_id','symbol','name','mechanism','next_scheduled_date','est_amount_native','est_percent_of_supply','notes','sources']
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            r2 = dict(r)
            r2['sources'] = ';'.join(r2.get('sources', []))
            w.writerow(r2)

    print(f'Wrote: {json_path} and {csv_path}')

if __name__ == '__main__':
    main()
