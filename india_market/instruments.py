# Symbols are watchlist identifiers, NOT Dhan security IDs.
# Resolve actual security IDs using Dhan's current instrument master.

INDEX_WATCHLIST = {
    "NIFTY 50": "NIFTY",
    "BANK NIFTY": "BANKNIFTY",
    "FINNIFTY": "FINNIFTY",
}

DEFAULT_STOCK_WATCHLIST = [
    "RELIANCE",
    "HDFCBANK",
    "ICICIBANK",
    "SBIN",
    "INFY",
    "TCS",
    "LT",
    "TATAPOWER",
    "NTPC",
    "BHARTIARTL",
]

def normalize_symbol(symbol: str) -> str:
    return symbol.strip().upper()
