import yfinance as yf
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium import webdriver
from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
from datetime import date
from datetime import datetime, timedelta
from Secrets import Secrets
import pandas as pd
from sqlalchemy import create_engine
import pygsheets
import os.path
import time


def last_friday(reference_date=None):
    if reference_date is None:
        reference_date = datetime.today()
    offset = (reference_date.weekday() - 4) % 7  # 4 = Friday
    last_friday_date = reference_date - timedelta(days=offset)
    return last_friday_date.strftime('%Y-%m-%d')

def last_friday_numbers(reference_date=None):
    if reference_date is None:
        reference_date = datetime.today()
    offset = (reference_date.weekday() - 4) % 7  # 4 = Friday
    last_friday_date = reference_date - timedelta(days=offset)
    return last_friday_date.strftime('%m/%d/%Y')

last_friday = str(last_friday())
print(last_friday)


client = pygsheets.authorize(service_account_file="market-search-2023-48a880c79a7c.json")
spreadsht = client.open("Coverage List Worksheet")
worksht = spreadsht.worksheet("title", "Most Recent")

all_tickers = []
for i in range(2, 66): #change the range to match the number of tickers in the worksheet
    all_tickers.append(worksht.get_value("B" + str(i)).replace("-", "."))
    print(all_tickers[-1])

print(all_tickers)

all_prices = []


for ticker in all_tickers:
    try:
        data = yf.download([ticker], period='5d', auto_adjust=False)
        try:
            
            print(ticker)
            print(round(data.loc[last_friday, 'Close'].iloc[0], 2))
            all_prices.append(round(data.loc[last_friday, 'Close'].iloc[0], 2))
        except:
            try:
                print(round(data['Close'].iloc[-1], 2))
                all_prices.append(round(data['Close'].iloc[-1], 2))
            except:
                print("No Ticker")
                all_prices.append("")
    except:
        print("No Data")
        all_prices.append("")

print(all_prices)


df = pd.DataFrame()

df[last_friday_numbers()] = pd.Series(all_prices)
print(df)


client = pygsheets.authorize(service_account_file="market-search-2023-48a880c79a7c.json")
spreadsht = client.open("testing")
worksht = spreadsht.worksheet("title", "Sheet2")
worksht.set_dataframe(df,(1,20)) #add everytime a new quarter happens
