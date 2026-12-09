# Data Cleaning Checklist (Pandas)

## What I did
(Write 3-4 sentences in your own words: the messy dataset you used, the
problems you found, and the steps you took to fix them.)

## Files
- `messy_customers.csv`   - raw data with missing values, duplicates, wrong types and messy text
- `clean_data.py`         - the cleaning script
- `cleaned_customers.csv` - the result
- `screenshots/`          - before and after outputs

## Checklist I followed
1. Look first: `df.isna().sum()`, `df.dtypes`
2. Clean text: `.str.strip().str.title()`
3. Fix types: `pd.to_datetime`, `pd.to_numeric`
4. Remove duplicates: `drop_duplicates()`
5. Handle missing values: `fillna()` or `dropna()`
6. Check again and save

## How to run
    pip install pandas
    python clean_data.py

## What I learned
(Write in your own words. Ideas to reflect on: why did cleaning the text
before drop_duplicates() matter? When is fillna() better than dropna(), and
which choice did I make for each column and why? What happened to "N/A" in
the amount column?)
