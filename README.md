# Flight Deal Finder

Checks round-trip flight prices from London (LHR) to the cities in your Google Sheet and emails you when a flight costs less than your target price.

## How it works

1. **`DataManager`** (`data_manager.py`) reads the destination list from a Google Sheet through [Sheety](https://sheety.co).
2. **`FlightSearch`** (`flight_search.py`) searches Google Flights through [SerpApi](https://serpapi.com) for a trip leaving tomorrow and returning in 6 months, priced in GBP.
3. **`find_cheapest_flight`** (`flight_data.py`) picks the cheapest priced flight and returns it as a `FlightData` object.
4. **`NotificationManager`** (`notification_manager.py`) emails you over SMTP if that price is below the sheet's `lowestPrice`.

Responses are cached in `flight_cache.sqlite` for one hour, which saves SerpApi credits. Sheety responses are never cached.

## Google Sheet format

The sheet needs a tab named `prices` with these columns:

| city | iataCode | lowestPrice |
|------|----------|-------------|
| Paris | CDG | 54 |
| Tokyo | NRT | 485 |

## Setup

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```powershell
uv sync
```

Copy `.env.example` to `.env` and fill in every value:

| Variable | What it is |
|----------|------------|
| `SHEETY_PRICES_ENDPOINT` | Your Sheety endpoint URL, ending in `/prices` |
| `SHEETY_USERNAME`, `SHEETY_PASSWORD` | The Basic Auth login you set in Sheety |
| `SERPAPI_API_KEY` | Your SerpApi key |
| `EMAIL_ADDRESS` | The email account that sends the alert (alerts go to the same address) |
| `EMAIL_PASSWORD` | For Gmail, an [App Password](https://myaccount.google.com/apppasswords), not your normal password |
| `SMTP_HOST` | Optional, defaults to `smtp.gmail.com` |

Never commit `.env`.

## Run

```powershell
uv run main.py
```

To change the departure airport, edit `ORIGIN_CITY_IATA` in `main.py`.
