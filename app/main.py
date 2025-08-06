from fastapi import FastAPI
from app.tools.fetch import get_stock_price, get_company_summary, get_historical_data


app = FastAPI(
    title="Google Finance MCP Server",
    description="Atomic tools to fetch stock prices, summaries, and historical data.",
    version="1.0.0"
)

@app.get("/get_stock_price")
def stock_price(ticker: str):
    return get_stock_price(ticker)

@app.get("/get_company_summary")
def company_summary(ticker: str):
    return get_company_summary(ticker)

@app.get("/get_historical_data")
def historical_data(ticker: str, period: str = "5d"):
    return get_historical_data(ticker, period)

