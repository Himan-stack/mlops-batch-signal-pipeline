import numpy as np


def process_data(df, window):
    df["rolling_mean"] = df["close"].rolling(window=window).mean()

    df["signal"] = np.where(
        df["close"] > df["rolling_mean"],
        1,
        0
    )

    signal_rate = float(df["signal"].mean())

    return df, signal_rate