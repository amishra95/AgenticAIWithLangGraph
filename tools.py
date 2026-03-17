from langchain_core.tools import tool
import yfinance as yf

@tool
def get_stock_price(ticker: str) -> dict:
    """Get the current stock price and basic info for a given ticker."""
    stock = yf.Ticker(ticker)
    info = stock.info
    
    return {
        "price": info["currentPrice"],
        "change": info["regularMarketChangePercent"],
        "volume": info["volume"],
        "marketCap": info["marketCap"]
    }

