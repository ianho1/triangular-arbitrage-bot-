import ccxt
import pandas as pd

def fetch_ohlcv(symbol, timeframe='1m', limit=1000, filename=None):
    exchange = ccxt.kraken()
    bars = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
    df = pd.DataFrame(bars, columns=['timestamp','open','high','low','close','volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    if filename:
        df.to_csv(filename, index=False)
    return df

if __name__ == "__main__":
    fetch_ohlcv('BTC/USDT', filename='data/BTCUSDT.csv')
    fetch_ohlcv('ETH/BTC', filename='data/ETHBTC.csv')
    fetch_ohlcv('ETH/USDT', filename='data/ETHUSDT.csv')
