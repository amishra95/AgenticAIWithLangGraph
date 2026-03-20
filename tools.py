from langchain_core.tools import tool
import yfinance as yf

@tool
def get_stock_price(ticker: str) -> dict:
    stock = yf.Ticker(ticker)
    info = stock.info
    return {
       "price": info["currentPrice"],
        "change": info["regularMarketChangePercent"],
        "volume": info["volume"],
        "marketCap": info["marketCap"]

    }

@tool
def get_recent_news(ticker: str) -> list:
    stock = yf.Ticker(ticker)
    news = stock.news
    return news[:5]
