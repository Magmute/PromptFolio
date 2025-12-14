import time

import pandas as pd
import yfinance as yf

from data.cache import get_cache
from data.models import Price

# Global cache instance
_cache = get_cache()

# In-memory cache for price snapshots to avoid rate limiting
_price_snapshot_cache = {}
_price_cache_timeout = 300  # 5 minutes cache for price snapshots


def get_prices(ticker: str, start_date: str, end_date: str) -> list[Price]:
    """Fetch price data from cache or yfinance."""
    # Check cache first
    if cached_data := _cache.get_prices(ticker):
        # Filter cached data by date range and convert to Price objects
        filtered_data = [
            Price(**price)
            for price in cached_data
            if start_date <= price["time"] <= end_date
        ]
        if filtered_data:
            return filtered_data

    # If not in cache or no data in range, fetch from yfinance
    try:
        stock = yf.Ticker(ticker)
        # Convert start_date and end_date to yfinance format
        history = stock.history(start=start_date, end=end_date, interval="1d")

        if history.empty:
            return []

        # Convert to Price objects
        prices = []
        for date, row in history.iterrows():
            price_data = Price(
                time=date.strftime("%Y-%m-%d"),
                open=float(row["Open"]),
                close=float(row["Close"]),
                high=float(row["High"]),
                low=float(row["Low"]),
                volume=int(row["Volume"]),
            )
            prices.append(price_data)

        if not prices:
            return []

        # Cache the results as dicts
        _cache.set_prices(ticker, [p.model_dump() for p in prices])
        return prices

    except Exception as e:
        # Don't print error for rate limiting to avoid spamming logs
        if "Rate limited" not in str(e):
            print(f"Error fetching price data for {ticker}: {str(e)}")
        # Return empty list instead of raising exception for better resilience
        return []


def get_market_cap(
    ticker: str,
    end_date: str,
) -> float | None:
    """Fetch market cap using yfinance."""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        # Get market cap from yfinance info
        market_cap = info.get("marketCap")

        if market_cap is not None:
            return float(market_cap)

        return None

    except Exception as e:
        print(f"Error fetching market cap for {ticker}: {str(e)}")
        return None


def prices_to_df(prices: list[Price]) -> pd.DataFrame:
    """Convert prices to a DataFrame."""
    df = pd.DataFrame([p.model_dump() for p in prices])
    df["Date"] = pd.to_datetime(df["time"])
    df.set_index("Date", inplace=True)
    numeric_cols = ["open", "close", "high", "low", "volume"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df.sort_index(inplace=True)
    return df


# Update the get_price_data function to use the new functions
def get_price_data(ticker: str, start_date: str, end_date: str) -> pd.DataFrame:
    prices = get_prices(ticker, start_date, end_date)
    return prices_to_df(prices)


def get_price_snapshot(ticker: str):
    """
    Get current price snapshot for a ticker using yfinance.
    Returns a dict with price and day_change_percent to maintain compatibility.
    """
    current_time = time.time()

    # Check in-memory cache first
    if ticker in _price_snapshot_cache:
        cached_data, timestamp = _price_snapshot_cache[ticker]
        if current_time - timestamp < _price_cache_timeout:
            return cached_data

    try:
        # Create ticker object
        stock = yf.Ticker(ticker)

        # Get today's data with session delay to avoid rate limiting
        history = stock.history(period="2d", interval="1d")

        if not history.empty:
            # Get the most recent data (today or last trading day)
            latest_data = history.iloc[-1]
            previous_data = history.iloc[-2] if len(history) > 1 else latest_data

            current_price = latest_data["Close"]
            previous_price = previous_data["Close"]

            # Calculate percentage change
            if previous_price > 0:
                day_change_percent = (
                    (current_price - previous_price) / previous_price
                ) * 100
            else:
                day_change_percent = 0.0

            result = {
                "price": float(current_price),
                "day_change_percent": float(day_change_percent),
            }
        else:
            # Fallback to basic info if no history data
            try:
                info = stock.info
                price = info.get("currentPrice", info.get("regularMarketPrice", 0.0))
                result = {
                    "price": float(price) if price else 0.0,
                    "day_change_percent": 0.0,
                }
            except:
                result = {"price": 0.0, "day_change_percent": 0.0}

        # Cache the result
        _price_snapshot_cache[ticker] = (result, current_time)
        return result

    except Exception as e:
        # Don't print error for rate limiting to avoid spamming logs
        if "Rate limited" not in str(e):
            print(f"Error fetching price data for {ticker}: {str(e)}")

        # Return fallback values
        return {"price": 0.0, "day_change_percent": 0.0}
