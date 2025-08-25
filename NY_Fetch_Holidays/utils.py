import requests
import pandas as pd
import numpy as np
import duckdb
import datetime

def create_dataFrame(start_date, end_date):
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    df = pd.DataFrame({'date': date_range})
    df['type'] = np.where(df['date'].dt.weekday < 5, 'weekday', 'weekend')
    return df

def fetch_holiday_data(start_year, country_code="US"):
    """Fetches holiday data from the API for each year from start_year to current year."""
    url = "https://date.nager.at/api/v3/publicholidays/"
    holidays = []
    for year in range(start_year, datetime.datetime.now().year + 1):
        response = requests.get(f"{url}{year}/{country_code}")
        holidays.extend(response.json())
    return holidays

def filter_holidays(holidays, state_code="US-NY"):
    """Filters holidays for a specific state or those without counties."""
    return [h for h in holidays if not h.get('counties') or state_code in h.get('counties', [])]

def create_holiday_dataframe(holidays):
    """Converts filtered holidays to a DataFrame with parsed dates."""
    df = pd.DataFrame(holidays)
    if not df.empty:
        df['date'] = pd.to_datetime(df['date'])
    return df

def write_to_duckdb(df, db_path, table_name):
    """Writes the DataFrame to a DuckDB database."""
    con = duckdb.connect(db_path)
    con.execute(f"CREATE TABLE IF NOT EXISTS {table_name} AS SELECT * FROM df")
    print(con.execute(f"SELECT * FROM {table_name}").df())
    con.close()

def join_using_duckdb(df, holidays_df):
    """Joins the main DataFrame with the holidays DataFrame."""
    con = duckdb.connect()
    result = con.execute("""
        SELECT m.date, m.type, h.name AS holiday_name
        FROM df m
        LEFT JOIN holidays_df h ON m.date = h.date
    """).df()
    con.close()
    return result
