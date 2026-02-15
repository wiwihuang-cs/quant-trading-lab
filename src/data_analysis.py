import ccxt
import pandas as pd 

class DataLoader:
    def __init__(self, exchange_name, symbol, timeframe, limit):
        self.exchange = getattr(ccxt, exchange_name)()
        self.symbol = symbol
        self.timeframe = timeframe
        self.limit = limit
    def load_data_to_dataframe(self):
        ohlcv = self.exchange.fetch_ohlcv(
            self.symbol,
            self.timeframe,
            limit= self.limit,
        )
        df_ohlcv = pd.DataFrame(
            ohlcv,
            columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'],
        )
        df_ohlcv['timestamp'] = pd.to_datetime(df_ohlcv['timestamp'], unit='ms')
        return df_ohlcv
