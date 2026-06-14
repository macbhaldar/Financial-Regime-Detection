import pandas as pd

def summarize(features, states):
    df = features.copy()
    df['state'] = states
    return df.groupby('state').agg(['mean','std'])
