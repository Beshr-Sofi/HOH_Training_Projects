# DuckDB US-NY Holidays Project

This project demonstrates how to fetch US public holiday data, filter for New York state holidays, and store the results in a DuckDB database using Python and pandas.

## Features
- Fetches public holiday data from the [Nager.Date API](https://date.nager.at/)
- Filters holidays for New York state (US-NY)
- Creates a daily date DataFrame with weekday/weekend classification
- Joins holiday data with the date DataFrame
- Stores the final DataFrame in a DuckDB database

## Project Structure
```
├── test.py         # Main script to run the workflow
├── utils.py        # Helper functions for data fetching, processing, and DB operations
├── mydb.db         # DuckDB database file (created after running the script)
```

## Requirements
- Python 3.8+
- pandas
- numpy
- requests
- duckdb

Install dependencies with:
```bash
pip install pandas numpy requests duckdb
```

## Usage
Run the main script:
```bash
python test.py
```

This will:
1. Fetch all US holidays from 2015 to the current year
2. Filter for New York state holidays
3. Create a date DataFrame and join with holidays
4. Store the result in `mydb.db` in a table called `holidays`

## Customization
- To change the state, modify the `state_code` parameter in `test.py`.
- To change the date range, adjust `start_date` and `end_date` in `test.py`.

## License
This project is for educational purposes.
