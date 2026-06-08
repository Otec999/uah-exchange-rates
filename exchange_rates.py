"""
UAH Exchange Rate Viewer
========================
Fetches and displays current exchange rates for UAH (Ukrainian Hryvnia)
using the National Bank of Ukraine (NBU) official API.

API: https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange
"""

import json
import sys
from datetime import datetime
try:
    import urllib.request
    import urllib.error
except ImportError:
    print("Error: urllib is required (standard library).")
    sys.exit(1)


# ── Configuration ──────────────────────────────────────────────────────────

NBU_API_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange"

# Currencies to display (ISO 4217 codes) — add or remove as needed.
CURRENCIES = {
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
    "PLN": "Polish Zloty",
    "CHF": "Swiss Franc",
    "CZK": "Czech Koruna",
    "TRY": "Turkish Lira",
    "XAU": "Gold (1 oz)",
}


# ── API Client ─────────────────────────────────────────────────────────────

def fetch_exchange_rates() -> list[dict]:
    """
    Fetch all exchange rates from the NBU API.

    Returns:
        List of currency entries from the API.

    Raises:
        SystemExit: If the network request fails or the response is invalid.
    """
    req = urllib.request.Request(
        NBU_API_URL + "?json",
        headers={"User-Agent": "UAH-Exchange-Viewer/1.0"},
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            raw = response.read().decode("utf-8")
            data: list[dict] = json.loads(raw)
    except urllib.error.URLError as e:
        print(f"[ERROR] Network error: {e.reason}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print("[ERROR] Invalid response from API (not valid JSON).", file=sys.stderr)
        sys.exit(1)

    if not data:
        print("[ERROR] API returned an empty response.", file=sys.stderr)
        sys.exit(1)

    return data


def build_rate_map(data: list[dict]) -> dict[str, dict]:
    """
    Convert the raw API response into a lookup map keyed by currency code.

    Args:
        data: Raw list of currency entries from the NBU API.

    Returns:
        Dictionary: { "USD": { "rate": ..., "txt": ..., ... }, ... }
    """
    return {entry["cc"]: entry for entry in data if "cc" in entry}


# ── Display ────────────────────────────────────────────────────────────────

def get_date_from_data(data: list[dict]) -> str:
    """Extract the exchange date from the API response (first entry)."""
    if data and "exchangedate" in data[0]:
        return data[0]["exchangedate"]
    return datetime.now().strftime("%d.%m.%Y")


def print_header(date_str: str) -> None:
    """Print the application header."""
    width = 68
    print("=" * width)
    print("  UAH EXCHANGE RATES  |  National Bank of Ukraine")
    print(f"  Date: {date_str}")
    print("=" * width)


def print_rates(rates: dict[str, dict]) -> None:
    """Print exchange rate rows for configured currencies."""
    if not rates:
        print("\n  [WARNING] No rate data available.\n")
        return

    print(f"  {'Currency':<20} {'Code':<6} {'Rate (UAH)':<15}")
    print(f"  {'-' * 20} {'-' * 6} {'-' * 15}")

    for code, label in CURRENCIES.items():
        entry = rates.get(code)
        if entry:
            rate = entry["rate"]
            print(f"  {label:<20} {code:<6} {rate:<15.4f}")
        else:
            print(f"  {label:<20} {code:<6} {'N/A':<15}")


def print_footer(rates: dict[str, dict]) -> None:
    """Print conversion examples using actual rates."""
    print("-" * 68)
    print("  Conversion examples (1 unit of currency -> UAH):")
    print()

    for code in ("USD", "EUR", "GBP"):
        entry = rates.get(code)
        if entry:
            print(f"    1 {code}  =  {entry['rate']:.4f} UAH")
    print("-" * 68)


# ── Main ───────────────────────────────────────────────────────────────────

def main() -> None:
    """Entry point: fetch, parse, and display exchange rates."""
    print("\n  Fetching exchange rates from NBU...\n")

    data = fetch_exchange_rates()
    rates = build_rate_map(data)
    date_str = get_date_from_data(data)

    print_header(date_str)
    print_rates(rates)
    print_footer(rates)
    print()


if __name__ == "__main__":
    main()

