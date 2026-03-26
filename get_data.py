import yfinance as yf
rr = yf.Ticker("RR.L")
import pandas as pd
#current price
print("Current price:", rr.info['currentPrice'])
#market cap
print("Market cap : ", rr.info['marketCap'] / 1e9, "billion")

#Financial statements
#Income Statement
print("Income Statement:")
income = rr.income_stmt
# The columns are years,most recent year first
years = income.columns
print(f"Years available: {[y.year for y in years]}\n")
key_rows = ['Total Revenue','Cost Of Revenue','Gross Profit','Research And Development','Operating Income','Interest Expense','Net Income']
#Loop through each metric and print values for all years
for row in key_rows:
    if row in income.index: # Check the row exists
        values = income.loc[row] # Get all years for the row
        print(f"{row}:")
        for year in years:
            val = values[year]
            if pd.notna(val):
                print(f" {year.year}: £{val/1e9:.2f}bn") # 2 decimal places
        print()


#Cash Flow Statement
# For DCF valuation, we need FREE CASH FLOW:
#   FCF = Operating Cash Flow − Capital Expenditure
#
# This is the cash the business generates that could be:
#   - Paid to shareholders (dividends)
#   - Used to pay down debt
#   - Reinvested in growth

print("Cash Flow Statement:")
cashflow = rr.cashflow

#Key cash flow metrics 
cash_rows = [
    'Operating Cash Flow', # cash generated from running the business
    'Capital Expenditure', #cash spent on fixed assets - negative value
    'Free Cash Flow', #whats left
]

for row in cash_rows: 
    if row in cashflow.index:
        values=cashflow.loc[row]
        print(f"{row}:")
        for year in cashflow.columns:
            val=values[year]
            if pd.notna(val):
                print(f" {year.year}: £{val/1e9:.2f}bn")
        print()

# Balance Sheet
#The balance sheet shows what the company OWNS and OWES at a point in time.
# Assets = Liabilities + Equity
# For our DCF, we need NET DEBT:
#   Net Debt = Total Debt − Cash
# If negative, the company has more cash than debt (net cash position).
print("Balance Sheet:")
balance = rr.balance_sheet

balance_rows = [ 
    'Total Debt',
    'Cash And Cash Equivalents',
]
for row in balance_rows:
    if row in balance.index:
        values = balance.loc[row]
        print(f"{row}:")
        for year in balance.columns:
            val = values[year]
            if pd.notna(val):
                print(f" {year.year}: £{val/1e9:.2f}bn")
        print(

        )
