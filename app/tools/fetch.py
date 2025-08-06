import yfinance as yf

def get_stock_price(ticker: str):
    """
    Returns the latest closing stock price for the given ticker symbol.
    """
    try:
        stock = yf.Ticker(ticker)
        price = stock.history(period="1d")["Close"].iloc[-1]
        return {"ticker": ticker.upper(), "price": round(price, 2)}
    except Exception as e:
        return {"error": str(e)}

def get_company_summary(ticker: str):
    """
    Returns the company's name, sector, and summary description.
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        return {
            "ticker": ticker.upper(),
            "name": info.get("longName"),
            "sector": info.get("sector"),
            "summary": info.get("longBusinessSummary")
        }
    except Exception as e:
        return {"error": str(e)}

def get_historical_data(ticker: str, period="5d"):
    """
    Returns historical OHLCV data for the given ticker and period.
    """
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period=period)
        return hist.reset_index().to_dict(orient="records")
    except Exception as e:
        return {"error": str(e)}
