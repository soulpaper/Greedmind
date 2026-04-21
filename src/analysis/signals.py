import polars as pl

def generate_signals(df: pl.DataFrame) -> pl.DataFrame:
    """
    Combines indicators and patterns to generate BUY/SELL/HOLD signals.
    """
    if df.is_empty():
        return df

    # Initialize columns
    df = df.with_columns([
        pl.lit("HOLD").alias("signal"),
        pl.lit("").alias("explanation")
    ])

    # 1. RSI Oversold (BUY)
    df = df.with_columns([
        pl.when(pl.col("rsi_14") < 30)
        .then(pl.lit("BUY"))
        .otherwise(pl.col("signal"))
        .alias("signal"),
        
        pl.when(pl.col("rsi_14") < 30)
        .then(pl.lit("RSI oversold"))
        .otherwise(pl.col("explanation"))
        .alias("explanation")
    ])

    # 2. Cup & Handle (BUY) - higher priority
    if "is_cup_handle" in df.columns:
        df = df.with_columns([
            pl.when(pl.col("is_cup_handle"))
            .then(pl.lit("BUY"))
            .otherwise(pl.col("signal"))
            .alias("signal"),
            
            pl.when(pl.col("is_cup_handle"))
            .then(pl.lit("Cup & Handle breakout detected"))
            .otherwise(pl.col("explanation"))
            .alias("explanation")
        ])

    # 3. Bollinger Squeeze + MA Breakout (BUY)
    if "is_squeeze" in df.columns and "sma_20" in df.columns:
        df = df.with_columns([
            pl.when((pl.col("is_squeeze")) & (pl.col("close") > pl.col("sma_20")))
            .then(pl.lit("BUY"))
            .otherwise(pl.col("signal"))
            .alias("signal"),
            
            pl.when((pl.col("is_squeeze")) & (pl.col("close") > pl.col("sma_20")))
            .then(pl.lit("Bollinger squeeze breakout"))
            .otherwise(pl.col("explanation"))
            .alias("explanation")
        ])

    # 4. RSI Overbought (SELL)
    df = df.with_columns([
        pl.when(pl.col("rsi_14") > 70)
        .then(pl.lit("SELL"))
        .otherwise(pl.col("signal"))
        .alias("signal"),
        
        pl.when(pl.col("rsi_14") > 70)
        .then(pl.lit("RSI overbought"))
        .otherwise(pl.col("explanation"))
        .alias("explanation")
    ])

    return df
