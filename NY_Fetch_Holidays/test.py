import datetime
from utils import (
    create_dataFrame,
    fetch_holiday_data,
    filter_holidays,
    create_holiday_dataframe,
    write_to_duckdb,
    join_using_duckdb
)
        
if __name__ == "__main__":
    start_date = '2015-01-01'
    end_date = datetime.date.today()
    db_path = 'mydb.db'
    table_name = 'holidays'

    df = create_dataFrame(start_date, end_date)
    all_holidays = fetch_holiday_data(2015)
    filtered_holidays = filter_holidays(all_holidays, state_code="US-NY")
    holidays_df = create_holiday_dataframe(filtered_holidays)

    if not holidays_df.empty:
        df = join_using_duckdb(df, holidays_df)
    df['state'] = 'NY'

    write_to_duckdb(df, db_path, table_name)