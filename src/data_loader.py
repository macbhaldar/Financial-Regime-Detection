import yfinance as yf

def load_data(symbol='^NSEI', start='2015-01-01'):
    return yf.download(symbol, start=start, auto_adjust=True)
