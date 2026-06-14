import numpy as np
import pandas as pd

def build_features(df):
    close = df['Close']
    ret = np.log(close / close.shift(1))
    vol = ret.rolling(20).std()
    ma20 = close.rolling(20).mean()
    ma100 = close.rolling(100).mean()
    ratio = ma20 / ma100
    X = pd.concat([ret, vol, ratio], axis=1).dropna()
    X.columns = ['return','volatility','ma_ratio']
    return X
