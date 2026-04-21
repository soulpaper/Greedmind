import polars as pl

def detect_squeezes(df: pl.DataFrame, window: int = 100) -> pl.DataFrame:
    """
    Detects Bollinger Squeezes based on bandwidth percentile.
    """
    if df.is_empty() or "bb_upper" not in df.columns:
        return df

    df = df.with_columns([
        ((pl.col("bb_upper") - pl.col("bb_lower")) / pl.col("bb_middle")).alias("bandwidth")
    ])

    # Calculate percentile threshold (e.g., bottom 25%)
    # Polars doesn't have a direct rolling_percentile, so we use a simplified threshold
    # or calculate the threshold over the window.
    df = df.with_columns([
        pl.col("bandwidth").rolling_min(window_size=window).alias("min_bandwidth")
    ])

    # A squeeze is when current bandwidth is near the historical minimum
    # Here we define it as within 20% of the range from min to median, 
    # but for simplicity, let's use a fixed threshold or a relative one.
    df = df.with_columns([
        (pl.col("bandwidth") < pl.col("bandwidth").rolling_mean(window_size=window) * 0.8).alias("is_squeeze")
    ])

    return df

def detect_cup_and_handle(df: pl.DataFrame) -> pl.DataFrame:
    """
    Detects a simplified Cup and Handle pattern.
    """
    if df.is_empty() or "close" not in df.columns:
        return df

    # We need a lookback to find the pattern
    # This is a complex pattern to vectorize perfectly in Polars without loops, 
    # but we can use some heuristics.
    
    # 1. Left Rim: Highest high in the last 100 periods, at least 40 periods ago.
    # 2. Bottom: Lowest low between Left Rim and 10 periods ago.
    # 3. Right Rim: A high near the Left Rim price in the last 10 periods.
    # 4. Handle: A small dip after Right Rim.
    
    # For now, let's implement a very basic version that checks:
    # - Is current price breaking above a local resistance?
    # - Was there a significant dip and recovery before?
    
    df = df.with_columns([
        pl.col("close").rolling_max(window_size=50).shift(10).alias("local_resistance"),
        pl.col("close").rolling_min(window_size=40).shift(5).alias("recent_low")
    ])
    
    df = df.with_columns([
        (
            (pl.col("close") > pl.col("local_resistance")) & # Breakout
            (pl.col("recent_low") < pl.col("local_resistance") * 0.9) & # Significant dip (Cup)
            (pl.col("close") < pl.col("local_resistance") * 1.1) # Not too far from resistance yet
        ).alias("is_cup_handle")
    ])
    
    return df
