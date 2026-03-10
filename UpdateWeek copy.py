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
    offset = (reference_date.weekday() - 1) % 7  # 4 = Friday # 1 = Tuesday
    last_friday_date = reference_date - timedelta(days=offset)
    return last_friday_date.strftime('%Y-%m-%d')

def last_friday_numbers(reference_date=None):
    if reference_date is None:
        reference_date = datetime.today()
    offset = (reference_date.weekday() - 1) % 7  # 4 = Friday
    last_friday_date = reference_date - timedelta(days=offset)
    return last_friday_date.strftime('%m/%d/%Y')

last_friday = str(last_friday())
print(last_friday)




all_prices = []


ticker = "005930.KS"

print(ticker)
data = yf.download([ticker], period='5d', auto_adjust=False)
print(data)
print(round(data['Close'].iloc[-1], 2))
all_prices.append(round(data['Close'].iloc[-1], 2))

print(all_prices)

