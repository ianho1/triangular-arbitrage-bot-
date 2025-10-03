# Kraken Arbitrage Bot

A simple crypto arbitrage bot built with Python.

## Structure
- data/ → historical OHLCV data
- strategies/ → trading strategies (e.g., triangular arbitrage)
- utils/ → helper functions (API, data fetcher)
- backtest.py → run strategy in Backtrader
- live_trading.py → live trading on Kraken
- .env → API keys (never commit this!)
