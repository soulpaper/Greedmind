import polars as pl

def calculate_indicators(df: pl.DataFrame) -> pl.DataFrame:
    """
    Calculates technical indicators (SMA_20, RSI_14) using Polars expressions.
    Input: Polars DataFrame with 'close' column.
    """
    if df.is_empty():
        return df

    # SMA calculation
    df = df.with_columns([
        pl.col("close").rolling_mean(window_size=20).alias("sma_20")
    ])

    # Bollinger Bands calculation
    df = df.with_columns([
        pl.col("close").rolling_std(window_size=20).alias("bb_std")
    ])
    
    df = df.with_columns([
        pl.col("sma_20").alias("bb_middle"),
        (pl.col("sma_20") + (2 * pl.col("bb_std"))).alias("bb_upper"),
        (pl.col("sma_20") - (2 * pl.col("bb_std"))).alias("bb_lower")
    ])
    
    # Cleanup temporary columns
    df = df.drop(["bb_std"])

    # Ichimoku Cloud calculation
    # Ensure high and low columns exist
    if "high" in df.columns and "low" in df.columns:
        df = df.with_columns([
            ((pl.col("high").rolling_max(window_size=9) + pl.col("low").rolling_min(window_size=9)) / 2).alias("tenkan_sen"),
            ((pl.col("high").rolling_max(window_size=26) + pl.col("low").rolling_min(window_size=26)) / 2).alias("kijun_sen")
        ])
        
        df = df.with_columns([
            ((pl.col("tenkan_sen") + pl.col("kijun_sen")) / 2).shift(26).alias("senkou_span_a"),
            ((pl.col("high").rolling_max(window_size=52) + pl.col("low").rolling_min(window_size=52)) / 2).shift(26).alias("senkou_span_b"),
            pl.col("close").shift(-26).alias("chikou_span")
        ])
    
    # RSI calculation (manual formula using Polars)
    # diff = close.diff()
    # gain = diff.where(diff > 0, 0).rolling_mean(14)
    # loss = -diff.where(diff < 0, 0).rolling_mean(14)
    # rs = gain / loss
    # rsi = 100 - (100 / (1 + rs))
    
    df = df.with_columns([
        pl.col("close").diff().alias("diff")
    ])
    
    df = df.with_columns([
        pl.when(pl.col("diff") > 0).then(pl.col("diff")).otherwise(0).alias("gain"),
        pl.when(pl.col("diff") < 0).then(-pl.col("diff")).otherwise(0).alias("loss")
    ])
    
    # Simple RSI (Wilder's smoothing is more complex, using simple moving average for gain/loss here for pure Polars)
    df = df.with_columns([
        pl.col("gain").rolling_mean(window_size=14).alias("avg_gain"),
        pl.col("loss").rolling_mean(window_size=14).alias("avg_loss")
    ])
    
    df = df.with_columns([
        (100 - (100 / (1 + (pl.col("avg_gain") / pl.col("avg_loss"))))).alias("rsi_14")
    ])
    
    # Cleanup temporary columns
    df = df.drop(["diff", "gain", "loss", "avg_gain", "avg_loss"])
    
    return df
