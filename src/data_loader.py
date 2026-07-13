import yfinance as yf


def get_stock_data(symbol="AAPL", period="1y", interval="1d"):
    """
    Hisse verisini Yahoo Finance'tan çeker.
    """
    data = yf.download(
        symbol,
        period=period,
        interval=interval,
        progress=False
    )
    return data