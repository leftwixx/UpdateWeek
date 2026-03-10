import pygsheets
import yfinance as yf
from datetime import datetime, timedelta
import pandas as pd


def fetch_fridays_prices(ticker):
    start_date = "2025-03-28"
    try:
        # 1. Download data
        data = yf.download(ticker, start=start_date, interval="1d", auto_adjust=False)
        
        if data.empty:
            return pd.DataFrame()

        # 2. Filter for Fridays
        fridays = data[data.index.dayofweek == 4].copy()
        
        # 3. Handle Multi-Index (if 'Close' is nested under the Ticker name)
        if isinstance(fridays.columns, pd.MultiIndex):
            close_prices = fridays['Close'][ticker]
        else:
            close_prices = fridays['Close']

        # 4. Clean up the data
        dates_list = fridays.index.strftime('%Y-%m-%d').tolist()
        prices_list = close_prices.round(2).tolist()
        
        # 5. Build the 2-row DataFrame
        df_final = pd.DataFrame([dates_list, prices_list])
        
        return df_final
    
    except Exception as e:
        print(f"Error fetching data: {e}")
        return pd.DataFrame()

def fetch_quarter_prices(ticker):
    # Your specific date list
    target_dates = [
        '2022-06-30', '2022-09-30', '2022-12-31', '2023-03-31', 
        '2023-06-30', '2023-09-30', '2023-12-31', '2024-03-28', 
        '2024-06-28', '2024-09-30', '2024-12-31', '2025-03-31', 
        '2025-06-30', '2025-09-30', '2025-12-31', '2026-02-20'
    ]
    
    try:
        # 1. Download data from the very first date to the last
        # We download the full range first to allow for "Forward Filling" missing dates
        data = yf.download(ticker, start=target_dates[0], end='2026-02-25', auto_adjust=False)
        
        if data.empty:
            return pd.DataFrame()

        # 2. Extract the 'Close' column (handling Multi-Index if necessary)
        if isinstance(data.columns, pd.MultiIndex):
            close_series = data['Close'][ticker]
        else:
            close_series = data['Close']

        # 3. Reindex to your target dates. 
        # method='ffill' picks the last trading day's price if the target is a holiday/weekend.
        final_series = close_series.reindex(pd.to_datetime(target_dates), method='ffill')

        # 4. Format for the 2-row output
        dates_list = [d for d in target_dates]
        prices_list = final_series.round(2).tolist()
        
        df_final = pd.DataFrame([dates_list, prices_list])
        
        return df_final
    
    except Exception as e:
        print(f"Error: {e}")
        return pd.DataFrame()



client = pygsheets.authorize(service_account_file="market-search-2023-48a880c79a7c.json")
spreadsht = client.open("Coverage List Worksheet")

df = fetch_fridays_prices("GLW") #change the ticker symbol as needed
print(df)
worksht = spreadsht.worksheet("title", "Weekly Changes")
worksht.set_dataframe(df,(100,4))


df2 = fetch_quarter_prices("GLW") #change the ticker symbol as needed
print(df2)
worksht2 = spreadsht.worksheet("title", "Most Recent")
worksht2.set_dataframe(df2,(100,7))