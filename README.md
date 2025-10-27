# Token Burn Schedules (Top‑50 by Market Cap)

This tool fetches the current top‑50 coins by market cap (from CoinGecko) and tries to determine **scheduled / recurring token burns** for each coin, plus recent burn stats where possible. It outputs both `CSV` and `JSON` with:

- `coin_id`, `symbol`, `name`
- `mechanism` — e.g., `quarterly auto-burn`, `buyback & burn`, `EIP-1559 ongoing`, `community burns`, `unscheduled/unknown`
- `next_scheduled_date` — ISO date if the burn appears to be on a **predictable schedule** (e.g., quarter‑end, month‑start); empty otherwise
- `est_amount_native` — estimated amount to be burned (if knowable ahead of time; usually blank)
- `est_percent_of_supply` — estimated percent of total supply to be burned (when a reliable estimate source exists; often blank)
- `notes` — quick human‑readable context
- `sources` — list of URLs the adapter relied on for its logic

> ⚠️ **Reality check:** Most projects **don’t pre‑announce** exact burn dates or volumes; many burns are discretionary or fully programmatic (e.g., ETH EIP‑1559) and depend on chain activity or revenue. This tool therefore:
> - **Classifies the burn mechanism** (if any)
> - Provides **predictable schedule dates** when that pattern is public (e.g., quarter‑end)
> - Pulls **recent burn stats** from public APIs (when available)
> - Leaves volume/percent empty if it cannot be known in advance

## Quick start

```bash
python -m venv .venv && . .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m burn_scraper.main --limit 50 --out out
```

Outputs will be in the `out/` folder:
- `burn_schedules.json`
- `burn_schedules.csv`

## Extending

Each coin adapter lives in `burn_scraper/adapters/`. Implement
```python
class Adapter(BaseAdapter):
    def match(self, coin): ...           # return True if adapter applies
    def describe(self, coin): ...        # return dict described below
```
Return dict shape:
```python
{
  "coin_id": "...",
  "symbol": "...",
  "name": "...",
  "mechanism": "quarterly auto-burn | buyback & burn | EIP-1559 ongoing | community burns | unscheduled/unknown",
  "next_scheduled_date": "YYYY-MM-DD" or None,
  "est_amount_native": float or None,
  "est_percent_of_supply": float or None,
  "notes": "text",
  "sources": ["https://..."]
}
```

## Implemented adapters (initial set)
- **BNB** — quarterly *auto‑burn* pattern (date predictable ≈ quarter‑end; volume not knowable ahead of time)
- **OKB** — quarterly *buyback & burn* pattern (date predictable ≈ quarter‑end; volume discretionary)
- **ETH** — *EIP‑1559 ongoing burn* (not scheduled; includes recent burned stats via public API when available)
- **SHIB** — *community burns* (not scheduled; includes recent burned stats via public API when available)

> You can add more adapters for coins like **LUNC**, **LEO**, **HT**, **TRX**, **XRP (escrow, not burns)**, etc. Patterns vary a lot.

## Disclaimer

Use at your own risk. Endpoints can change; verify sources before making decisions. This code is for research/monitoring.
