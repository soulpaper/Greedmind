import polars as pl
from datetime import datetime

def aggregate_ticks(ticks_list):
    """
    Aggregates a list of tick dictionaries into 1-minute OHLCV candles.
    Input: List of dicts [{'price': float, 'volume': int, 'time': str, 'timestamp': str}, ...]
    The 'timestamp' field is expected to be an ISO format string from RedisClient.
    """
    if not ticks_list:
        return pl.DataFrame()

    # Create DataFrame
    df = pl.DataFrame(ticks_list)

    # Convert timestamp string to datetime
    df = df.with_columns(
        pl.col("timestamp").str.to_datetime(time_unit="us", time_zone="UTC")
    )

    # Sort by timestamp
    df = df.sort("timestamp")

    # Resample to 1-minute intervals
    # '1m' is the interval
    # We aggregate: open(first), high(max), low(min), close(last), volume(sum)
    ohlcv = (
        df.group_by_dynamic("timestamp", every="1m")
        .agg([
            pl.col("price").first().alias("open"),
            pl.col("price").max().alias("high"),
            pl.col("price").min().alias("low"),
            pl.col("price").last().alias("close"),
            pl.col("volume").sum().alias("volume")
        ])
    )

    return ohlcv
