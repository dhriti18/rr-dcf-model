# ROLLS-ROYCE DCF VALUATION MODEL
# This model projects Free Cash Flow by segment, discounts at WACC,and calculates implied share price vs current market price.

from unittest import result
import pandas as pd
import numpy as np

#Loading historical data 
# Segment Data from CSV for projection base
# Latest financial for net debt, shares outstanding

segments = pd.read_csv('segment_data.csv')

#2025 as base year for projections
base_year = 2025
base_data = segments[segments['year'] == base_year]
print("Base year data(2025):")
for _,row in base_data.iterrows():
    print(f"{row['segment']}: Revenue £{row['revenue_bn']:.2f}bn |"
          , f"Operating Profit £{row['operating_profit_bn']:.2f}bn |",
            f"Margin {row['operating_margin_pct']:.1f}%")
total_revenue = base_data['revenue_bn'].sum()
total_profit = base_data['operating_profit_bn'].sum()
print(f"\n{'TOTAL':20} Revenue: £{total_revenue:.2f}bn  |  "
      f"Op Profit: £{total_profit:.3f}bn  |  "
      f"Margin: {total_profit/total_revenue*100:.1f}%")

# Calculating WACC from real data
#WACC - Weighted Average Cost of Capital - Discount rate for dcf
#Formula : WACC = (E/V × Re) + (D/V × Rd × (1-T))
# Where:
# E = Market value of equity (market cap)
# D = Market value of debt (total debt from balance sheet)
# V = E + D (total capital)
# Re = Cost of equity (from CAPM)
# Rd = Cost of debt (interest expense / total debt)
# T = Tax rate (UK corporate = 25%)
# COST OF EQUITY (CAPM):  Re = Rf + β × (Rm - Rf)
# Where:
# Rf = Risk-free rate (UK 10-year gilt)
# β = Beta (stock's volatility vs market, from Yahoo Finance)
# Rm - Rf = Equity risk premium (academic estimate ~5%)
import yfinance as yf
import numpy as np

segments = pd.read_csv('segment_data.csv')
# get 2025 data for projections
base_year = 2025
base_data = segments[segments['year'] == base_year]
print("Rolls-Royce DCF Valuation Model")

print("\nBase year data (2025):")
for _,row in base_data.iterrows():
    print(f"{row['segment']}: Revenue £{row['revenue_bn']:.2f}bn |"
          , f"Operating Profit £{row['operating_profit_bn']:.2f}bn |",
            f"Margin {row['operating_margin_pct']:.1f}%")
total_revenue = base_data['revenue_bn'].sum()
total_profit = base_data['operating_profit_bn'].sum()
print(f"\n{'TOTAL':20} Revenue: £{total_revenue:.2f}bn  |  "
      f"Op Profit: £{total_profit:.3f}bn  |  "
      f"Margin: {total_profit/total_revenue*100:.1f}%")

#  Claculating WACC From Real Data
print("\nCalculating WACC:")

rr = yf.Ticker("RR.L") #pulling fresh data from yfinance
info =rr.info
balance = rr.balance_sheet
income = rr.income_stmt
# Beta — measures how volatile the stock is compared to the market
# Beta > 1 means more volatile than market (higher risk)
# Beta < 1 means less volatile (lower risk)
#Since it's cyclical ( tied to travel and defence cycled) we expect beta > 1
beta = info.get('beta',1.2) # Default to 1.2 if not available

#Market Cap - total value of all shares 
market_cap = info.get('marketCap', 0)
market_cap_bn = market_cap / 1e9

# Total Debt - from balance sheet ( includes short and long term debt)
total_debt = balance.loc['Total Debt'].iloc[0] 
total_debt_bn = total_debt / 1e9

# Interest expense
# to estimate cost of debt Rd=Interest Expense / Total Debt
interest_expense = abs(income.loc['Interest Expense'].iloc[0]) # absolute value since it's negative
interest_expense_bn = interest_expense / 1e9

print("WACC Inputs from Data:")
print(f"Beta: {beta:.2f}")
print(f"Market Cap: £{market_cap_bn:.1f}bn")
print(f"Total Debt: £{total_debt_bn:.2f}bn")
print(f"Interest Expense: £{interest_expense_bn:.3f}bn")

# External inputs for WACC calculation ( from verifiable sources)
#risk_free_rate = 4.6% # UK 10-year gilt yield - elevated due to inflation
# Equity Risk Premium (ERP) - academic estimate ~5%
# Tax Rate : UK Corporate Tax rate = 25%

risk_free_rate = 0.046
equity_risk_premium = 0.05
tax_rate = 0.25
print(f"Risk Free Rate: {risk_free_rate*100:.2f}%")
print(f"Equity Risk Premium: {equity_risk_premium*100:.2f}%")
print(f"Tax Rate: {tax_rate*100:.1f}%")

# Calculating WACC
# 1: Cost of Equity (CAPM)- Return required by shareholders to invest in RR
# Re = Rf + β × (Rm - Rf)
cost_of_equity = risk_free_rate + beta * equity_risk_premium

# 2: Cost of Debt - Effective interest rate paid on debt
# Rd = Interest Expense / Total Debt
if total_debt > 0:
    cost_of_debt = interest_expense / total_debt
else:
    cost_of_debt = 0.055 # default to 5.5%

#3: Capital Structure - Proportion of debt and equity in total capital
total_capital = market_cap + total_debt
weight_equity = market_cap/total_capital
weight_debt = total_debt/total_capital

#4: WACC Formula
# WACC = (E/V × Re) + (D/V × Rd × (1-T))
wacc_calculated = (weight_equity * cost_of_equity) + (weight_debt * cost_of_debt * (1 - tax_rate)) # debt is tax advantaged because interest is tax deductible

print("\nWACC CALCULATION \n")
print(f"Cost of Equity (CAPM):")
print(f"  Re = {risk_free_rate*100:.1f}% + ({beta:.2f} × {equity_risk_premium*100:.1f}%)")
print(f"  Re = {cost_of_equity*100:.1f}%")
print(f"\nCost of Debt:")
print(f"  Rd = £{interest_expense_bn:.3f}bn / £{total_debt_bn:.2f}bn")
print(f"  Rd = {cost_of_debt*100:.1f}%")
print(f"  After-tax Rd = {cost_of_debt*100:.1f}% × (1 - {tax_rate*100:.0f}%) = {cost_of_debt*(1-tax_rate)*100:.1f}%")
print(f"\nCapital Structure:")
print(f"  Equity weight: {weight_equity*100:.1f}%")
print(f"  Debt weight:   {weight_debt*100:.1f}%")
print(f"\nWACC = ({weight_equity*100:.1f}% × {cost_of_equity*100:.1f}%) + ({weight_debt*100:.1f}% × {cost_of_debt*(1-tax_rate)*100:.1f}%)")
print(f"WACC = {wacc_calculated*100:.2f}%")

wacc_base= wacc_calculated


#CALCULATING GROWTH PROJECTIONS FROM DATA

# MACRO AND INFLATION ASSUMPTIONS FROM OFFICIAL SOURCES
# UK GDP Growth Forecasts ( Bank of England, IMF, OECD) - 1.3%(2026),1.5%(2027),~1.4% after ( Source: IMF World Economic Outlook, January 2026)
# UK Inflation (Bank of England) : 2.0%

macro = {
    'gdp_gowth': {
        2026: 0.013,
        2027: 0.015,
        2028: 0.014,
        2029: 0.014,
        2030: 0.014
    },
    'inflation': 0.020,
}
print("\nMACRO ASSUMPTIONS:")
for year, gdp in macro['gdp_gowth'].items():
    print(f"  {year}: GDP Growth: {gdp*100:.1f}%")
print(f" UK Inflation TARGET: {macro['inflation']*100:.1f}%")

# Calculating Historical CAGR by segment
# Formula : (END Value / Start Value)^(1/number of years) - 1
# Why 2022-2025?
#   - 2020-2021 were COVID years (distorted)
#   - 2022-2025 represents the recovery/turnaround period
def calculate_cagr(df,segment_name,start_year=2022,end_year=2025):
    """Calclating CAGR for a segment's revenue"""
    seg_data = df[df['segment'] == segment_name]
    start_rev = seg_data[seg_data['year'] == start_year]['revenue_bn'].values[0]
    end_rev = seg_data[seg_data['year'] == end_year]['revenue_bn'].values[0]
    years = end_year - start_year

    cagr = (end_rev /start_rev)**(1/years) - 1
    return cagr
segment_names = [ 'Civil Aerospace', 'Defence', 'Power Systems']
historical_cagr = {}
print("\nHistorical CAGR (2022-2025):")
for seg in segment_names:
    cagr = calculate_cagr(segments, seg)
    historical_cagr[seg] = cagr
    
    seg_data = segments[segments['segment'] == seg].sort_values('year')
    rev_2022 = seg_data[seg_data['year'] == 2022]['revenue_bn'].values[0]
    rev_2025 = seg_data[seg_data['year'] == 2025]['revenue_bn'].values[0]
    print(f"{seg}:")
    print(f" Revenue :  £{rev_2022:.2f}bn (2022) to £{rev_2025:.2f}bn (2025)")
    print(f" CAGR: {cagr*100:.1f}% per year")
    print()
# Calculate Historical Margin Trends
def get_margin_data(df , segment_name):
    """Get current margin and historical trend for a segment"""
    seg_data = df[df['segment'] == segment_name].sort_values('year')
    margin_2022 = seg_data[seg_data['year'] == 2022]['operating_margin_pct'].values[0]/100
    margin_2025 = seg_data[seg_data['year'] == 2025]['operating_margin_pct'].values[0]/100
    annual_improvement = (margin_2025 - margin_2022)/3

    return {
        'current' : margin_2025,
        'prior': margin_2022,
        'annual_trend': annual_improvement
    }
margin_data ={}
print("\nHistorical Margin Trends:(2022-2025)")
for seg in segment_names:
    data = get_margin_data(segments, seg)
    margin_data[seg] = data
    
    direction = "↑" if data['annual_trend'] > 0 else "↓"
    print(f"{seg}:")
    print(f"  Margin: {data['prior']*100:.1f}% (2022) to {data['current']*100:.1f}% (2025)")
    print(f"  Trend: {data['annual_trend']*100:+.1f}pp per year {direction}")
    print()

    # Building Growth Projections 
    # Logic : High growth rates don't last forever. We will assume growth rates gradually decline and converge to a stable long-term rate (GDP growth)
    # growth(t) - historical X weight(t) + gdp x (1 - weight(t))
    # where weight(t) = (1 - decay_rate)^t
    # SCENARIO ADJUSTMENTS (momentum factors):
    #   - Bear (0.4): Recession kills growth
    #   - Base (0.7): Normal slowdown
    #   - Bull (1.0): Full momentum continues

projection_years = [2026,2027,2028,2029,2030]
momentum_factors = {
    'bear': 0.4,
    'base': 0.7,
    'bull': 1.0
}
decay_rate = 0.3

def build_growth_projection(historical_cagr, gdp_growth, momentum_factor, decay_rate):
    """Building 5 year growth projection"""
    adjusted_cagr = historical_cagr * momentum_factor
    
    projections = []
    for i, year in enumerate(projection_years):
        historical_weight = (1 - decay_rate) ** i
        gdp_weight = 1 - historical_weight
        
        growth = (adjusted_cagr * historical_weight) + (gdp_growth[year] * gdp_weight)
        
        growth = max(growth, gdp_growth[year] * 0.5)
        growth = min(growth, adjusted_cagr * 1.2)
        
        projections.append(round(growth, 4))
    
    return projections
# Projections for each scenario
scenarios = {}
print (" Calculated Growth Projections")
for scenario_name, momentum in momentum_factors.items():
    scenarios[scenario_name] = {'growth': {}}
    print(f"{scenario_name.upper()} CASE (momentum: {momentum})")
    for seg in segment_names:
        growth = build_growth_projection(
            historical_cagr[seg],
            macro['gdp_gowth'],
            momentum,
            decay_rate
        )
        scenarios[scenario_name]['growth'][seg] = growth
        growth_str = " → ".join([f"{g*100:.1f}%" for g in growth])
        print(f"  {seg:20} {growth_str}")
    
    print()

# Build Margin Projections
margin_adjustments = {
    'bear': -0.005,   # -0.5pp per year
    'base': 0.002,    # +0.2pp per year
    'bull': 0.005,    # +0.5pp per year
}

margin_caps = {
    'Civil Aerospace': {'min': 0.12, 'max': 0.26},
    'Defence': {'min': 0.10, 'max': 0.18},
    'Power Systems': {'min': 0.12, 'max': 0.22},
} # according to realistic industry leader benchmarks

print("Calculated Termninal Margins(2030)")
for scenario_name, annual_adj in margin_adjustments.items():
    scenarios[scenario_name]['terminal_margin'] = {}
    
    print(f"{scenario_name.upper()} CASE ({annual_adj*100:+.1f}pp/year)")
    
    for seg in segment_names:
        current = margin_data[seg]['current']
        terminal = current + (annual_adj * 5)
        terminal = max(terminal, margin_caps[seg]['min'])
        terminal = min(terminal, margin_caps[seg]['max'])
        
        scenarios[scenario_name]['terminal_margin'][seg] = round(terminal, 3)
        
        direction = "↑" if terminal > current else "↓" if terminal < current else "→"
        print(f"  {seg:20} {current*100:.1f}% → {terminal*100:.1f}% {direction}")
    
    print()
#WACC by Scenario
wacc_adjustments = {
    'bear': 0.020,
    'base': 0.000,
    'bull': -0.015,
}
print("WACC BY SCENARIO")
print(f"Base WACC (calculated): {wacc_base*100:.2f}%\n")

for scenario_name, adj in wacc_adjustments.items():
    wacc = wacc_base + adj
    scenarios[scenario_name]['wacc'] = round(wacc, 4)
    
    adj_str = f"{adj*100:+.1f}pp" if adj != 0 else "no adjustment"
    print(f"  {scenario_name.upper():6} WACC: {wacc*100:.2f}% ({adj_str})")
# Terminal Growth Rates by Scenario
terminal_growth_rates = {
    'bear': macro['inflation'],
    'base': macro['inflation'] + 0.005,
    'bull': macro['inflation'] + 0.010,
}

print("\nTERMINAL GROWTH BY SCENARIO")

for scenario_name, tg in terminal_growth_rates.items():
    scenarios[scenario_name]['terminal_growth'] = tg
    print(f"  {scenario_name.upper():6} Terminal Growth: {tg*100:.1f}%")

# Scenario Metadata

scenarios['bear']['name'] = 'Bear Case'
scenarios['bear']['description'] = 'Recession: growth stalls, margins compress, risk premium rises'

scenarios['base']['name'] = 'Base Case'
scenarios['base']['description'] = 'Recovery matures: growth normalises, margins stable'

scenarios['bull']['name'] = 'Bull Case'
scenarios['bull']['description'] = 'Persistent : strong growth, margin expansion'

# Summary
print("SCENARIO SUMMARY")

for key in ['bear', 'base', 'bull']:
    s = scenarios[key]
    print(f"{s['name'].upper()}: {s['description']}")
    print(f"  WACC: {s['wacc']*100:.1f}%  |  Terminal Growth: {s['terminal_growth']*100:.1f}%")
    print()

# DCF Calculations
print("DCF CALCULATIONS:")

# Additional data needed for DCF:
# 1: Shares Outstanding - from Yahoo Finance ( to calculate per share value)
shares_outstanding = info.get('sharesOutstanding', 8_350_000_000)
shares_outstanding_bn = shares_outstanding / 1e9
 #2: Cash to calculate Net Debt
cash = balance.loc['Cash And Cash Equivalents'].iloc[0]
cash_bn = cash / 1e9
# 3: Net Debt = Total Debt - Cash
net_debt = total_debt - cash
net_debt_bn = net_debt / 1e9
# current price for comparison
current_price = info.get('currentPrice', 1215)

print(f"Shares Outstanding: {shares_outstanding_bn:.2f}bn")
print(f"Total Debt: £{total_debt_bn:.2f}bn")
print(f"Cash: £{cash_bn:.2f}bn")
print(f"Net Debt: £{net_debt_bn:.2f}bn")
if net_debt < 0:
    print("Net Cash Position: More cash than debt")
else:
    print()
print(f"Current Share Price: £{info.get('currentPrice', 0):.2f}")

# =============================================================================
# FCF CONVERSION ASSUMPTIONS
# =============================================================================
#
# WHY FCF MARGIN METHOD?
#   The Operating Profit method (NOPAT - CapEx - WC) ignores Depreciation.
#   D&A is a non-cash expense — it reduces profit but doesn't use cash.
#   It should be added back to get true cash flow.
#   Instead of calculating all components separately, we use FCF Margin:
#   - 2025 actual FCF: £3.58bn
#   - 2025 actual Revenue: £20.04bn
#   - FCF Margin = £3.58 / £20.04 = 17.9% ≈ 18%
# SCENARIO ADJUSTMENTS:
#   Bear: 15% (margin compression, higher capex needs)
#   Base: 18% (maintain current performance)
#   Bull: 20% (operating leverage, efficiency gains)


fcf_assumptions = {
    'bear': 0.15,   # 15% FCF margin
    'base': 0.18,   # 18% FCF margin (based on 2025 actual)
    'bull': 0.20,   # 20% FCF margin
}

print("\nFCF ASSUMPTIONS\n")
print(f"FCF Margin (Bear):  {fcf_assumptions['bear']*100:.0f}%")
print(f"FCF Margin (Base):  {fcf_assumptions['base']*100:.0f}%")
print(f"FCF Margin (Bull):  {fcf_assumptions['bull']*100:.0f}%")
print(f"\nBased on 2025 actual: £3.58bn FCF / £20.04bn Revenue = 17.9%")


# Defining DCF function
def run_dcf(scenario_name,scenario_data,base_data,segment_names,projection_years,margin_data,fcf_assumptions,net_debt_bn,shares_outstanding_bn,total_revenue_base):
    """Run DCF valuation for one scenario - returns a dictionary with all results"""
    results = {
        'years': projection_years,
        'revenue': [],
        'operating_profit': [],
        'fcf': [],
        'discounted_fcf': [],
    }
    wacc = scenario_data['wacc']
    terminal_growth = scenario_data['terminal_growth']
    
    # Projecting Revenue and Profit by Segment
    segment_projections = {}
    for seg in segment_names:
        seg_base = base_data[base_data['segment'] == seg].iloc[0]
        base_revenue = seg_base['revenue_bn']

        # asusmpions for this segment
        growth_rates = scenario_data['growth'][seg]
        terminal_margin = scenario_data['terminal_margin'][seg]
        current_margin = margin_data[seg]['current']

        #Projecting margin path
        margin_path = []
        for i in range(5):
            progress = (i+1)/5
            margin = current_margin + (terminal_margin - current_margin) * progress
            margin_path.append(margin)
    
        # project revenue and profit year by year
        seg_revenue = []
        seg_profit = []
        prev_revenue = base_revenue
        for i in range(5):
            # revenue grows by growth rate
            revenue = prev_revenue * (1 + growth_rates[i])
            seg_revenue.append(revenue)
            # profit = revenue * margin
            profit = revenue * margin_path[i]
            seg_profit.append(profit)
            prev_revenue = revenue
        segment_projections[seg] = {
            'revenue': seg_revenue,
            'profit': seg_profit,
        }

    # Sum up all segments
    for i in range(5):
        total_rev= sum([segment_projections[seg]['revenue'][i] for seg in segment_names])
        total_profit = sum([segment_projections[seg]['profit'][i] for seg in segment_names]) 
        results['revenue'].append(total_rev)
        results['operating_profit'].append(total_profit)
    
    # FCF = Revenue × FCF Margin
    # Scenario-specific margins:
    #   Bear: 15% (compression)
    #   Base: 18% (maintain 2025 level)
    #   Bull: 20% (expansion)

    fcf_margin = fcf_assumptions[scenario_name]
    
    for i in range(5):
        rev = results['revenue'][i]
        fcf = rev * fcf_margin
        results['fcf'].append(fcf)
     # Discount FCF to present value - money in the future is worth less than money today
    for i in range(5):
        fcf = results['fcf'][i]
        year_number = i + 1
        discount_factor = (1 + wacc) ** year_number
        discounted_fcf = fcf / discount_factor
        results['discounted_fcf'].append(discounted_fcf)
    print(f"DEBUG {scenario_name}: discounted_fcf = {results['discounted_fcf']}")

    # calculating terminal value
    # value of all cashflow from year 6 onwards, after year 5 we assume fcf grows at a constant rate forever
    # Gordon Growth model
    # TV = (FCF(year 5) x (1+g))/ (WACC -g)  
    # TV needs to be discounted back to present
        
    final_fcf = results['fcf'][-1]  # Year 5 (2030) FCF
    
    # Terminal Value at end of year 5
    terminal_value = final_fcf * (1 + terminal_growth) / (wacc - terminal_growth)
    
    # Discount Terminal Value back to today
    discount_factor = (1 + wacc) ** 5
    discounted_tv = terminal_value / discount_factor
    
    results['terminal_value'] = terminal_value
    results['discounted_terminal_value'] = discounted_tv  

    # enterprise value and share price  ( Sum of discounted fcfs + discounted terminal value- total value of business)
    # Equity value = Enterprise value - Net Debt
    # Share price = Equity Value / Shares Outstanding

    # Dum discounted fcfs
    sum_pv_fcf = sum(results['discounted_fcf'])
    # enterprise value
    enterprise_value = sum_pv_fcf + discounted_tv
    
    # Equity Value (if net debt is negative, company has net cash, which adds value)
    equity_value = enterprise_value - net_debt_bn
    
    # Implied Share Price
    # Multiply by 100 to get pence
    implied_price_pence = (equity_value / shares_outstanding_bn) * 100
    
    results['sum_pv_fcf'] = sum_pv_fcf
    results['enterprise_value'] = enterprise_value
    results['equity_value'] = equity_value
    results['implied_price'] = implied_price_pence
    results['wacc'] = wacc
    results['terminal_growth'] = terminal_growth
    
    return results
#Run DCF for all 3 scenarios
dcf_results = {}
for scenario_name in ['bear', 'base', 'bull']:
    dcf_results[scenario_name] = run_dcf(
        scenario_name,
        scenarios[scenario_name],
        base_data,
        segment_names,
        projection_years,
        margin_data,
        fcf_assumptions,
        net_debt_bn,
        shares_outstanding_bn,
        total_revenue
    )
# Printing detailed results for each scenario
for scenario_name in ['bear', 'base', 'bull']:
    r = dcf_results[scenario_name]
    s = scenarios[scenario_name]
    
    print(f"\n{'='*70}")
    print(f"{s['name'].upper()}")
    print(f"{'='*70}")
    print(f"{s['description']}")
    print(f"WACC: {r['wacc']*100:.1f}%  |  Terminal Growth: {r['terminal_growth']*100:.1f}%")
    
    # Year-by-year table
    print(f"\n{'Year':<12}", end="")
    for year in projection_years:
        print(f"{year:>10}", end="")
    print()
    print("-" * 62)
    
    print(f"{'Revenue':<12}", end="")
    for rev in r['revenue']:
        print(f"£{rev:>7.1f}bn", end="")
    print()
    
    print(f"{'Op Profit':<12}", end="")
    for op in r['operating_profit']:
        print(f"£{op:>7.2f}bn", end="")
    print()
    
    print(f"{'FCF':<12}", end="")
    for fcf in r['fcf']:
        print(f"£{fcf:>7.2f}bn", end="")
    print()
    
    print(f"{'PV(FCF)':<12}", end="")
    for pv in r['discounted_fcf']:
        print(f"£{pv:>7.2f}bn", end="")
    print()
    
    # Valuation summary
    print(f"\n   VALUATION  ")
    print(f"Sum of PV(FCF):              £{r['sum_pv_fcf']:.1f}bn")
    print(f"Terminal Value (2030):       £{r['terminal_value']:.1f}bn")
    print(f"PV of Terminal Value:        £{r['discounted_terminal_value']:.1f}bn")
    print(f"Enterprise Value:            £{r['enterprise_value']:.1f}bn")
    print(f"Less: Net Debt:              £{net_debt_bn:.1f}bn")
    print(f"Equity Value:                £{r['equity_value']:.1f}bn")
    print(f"\nShares Outstanding:          {shares_outstanding_bn:.2f}bn")
    print(f"IMPLIED SHARE PRICE:         {r['implied_price']:.0f}p")
    print(f"Current Price:               {current_price:.0f}p")
    
    upside = (r['implied_price'] / current_price - 1) * 100
    if upside >= 0:
        print(f"UPSIDE:                      +{upside:.0f}%")
    else:
        print(f"DOWNSIDE:                    {upside:.0f}%")

# Valuation Summary Table

print("VALUATION SUMMARY")
print(f"{'Scenario':<12} {'Implied Price':>14} {'Current':>10} {'vs Current':>12}")
print("-" * 50)

for scenario_name in ['bear', 'base', 'bull']:
    r = dcf_results[scenario_name]
    upside = (r['implied_price'] / current_price - 1) * 100
    sign = "+" if upside >= 0 else ""
    print(f"{scenario_name.upper():<12} {r['implied_price']:>13.0f}p {current_price:>9.0f}p {sign}{upside:>10.0f}%")

print("-" * 50)

# Probability-weighted price (25% bear, 50% base, 25% bull)
weighted_price = (
    dcf_results['bear']['implied_price'] * 0.25 +
    dcf_results['base']['implied_price'] * 0.50 +
    dcf_results['bull']['implied_price'] * 0.25
)
weighted_upside = (weighted_price / current_price - 1) * 100
sign = "+" if weighted_upside >= 0 else ""
print(f"{'WEIGHTED':<12} {weighted_price:>13.0f}p {current_price:>9.0f}p {sign}{weighted_upside:>10.0f}%")
print("\n(Weighted = 25% Bear + 50% Base + 25% Bull)")

# SENSITIVITY ANALYSIS
print("\nSENSITIVITY ANALYSIS: IMPACT OF WACC AND TERMINAL GROWTH ON IMPLIED PRICE")
print("Base case highlighted with [brackets]\n")
wacc_range = [0.08, 0.09, 0.10, 0.11, 0.12]
tg_range = [0.015, 0.020, 0.025, 0.030, 0.035]
# Using base case FCF for sensitivity
base_fcf = dcf_results['base']['fcf'][-1]  # Final year FCF
# Use base case FCF for sensitivity
base_fcf = dcf_results['base']['fcf'][-1]  # Final year FCF

# Print header row
print(f"{'WACC →':<10}", end="")
for w in wacc_range:
    print(f"{w*100:>8.0f}%", end="")
print()
print(f"{'TG ↓':<10}", end="")
print("-" * 40)

sensitivity_data = []

for tg in tg_range:
    print(f"{tg*100:>6.1f}%    ", end="")
    
    for w in wacc_range:
        # Recalculate terminal value with different assumptions
        tv = base_fcf * (1 + tg) / (w - tg)
        discounted_tv = tv / ((1 + w) ** 5)
        
        # Recalculate PV of FCFs with new WACC
        pv_fcfs = sum(fcf / ((1 + w) ** (i+1)) for i, fcf in enumerate(dcf_results['base']['fcf']))
        
        # Enterprise Value and Share Price
        ev = pv_fcfs + discounted_tv
        equity = ev - net_debt_bn
        price = (equity / shares_outstanding_bn) * 100
        
        # Store for CSV
        sensitivity_data.append({
            'wacc': w,
            'terminal_growth': tg,
            'implied_price': price
        })
        
        # Highlight base case (WACC ~10%, TG ~2.5%)
        if abs(w - 0.10) < 0.005 and abs(tg - 0.025) < 0.003:
            print(f"[{price:>6.0f}]", end="")
        else:
            print(f"{price:>8.0f}", end="")
    
    print()
# STEP 4: EXPORT TO CSV
import os

# Create exports folder
export_folder = "exports"
os.makedirs(export_folder, exist_ok=True)
print("EXPORTING TO CSV")

# CSV 1: HISTORICAL FINANCIALS
segments.to_csv(f"{export_folder}/historical_financials.csv", index=False)
print(f"Saved: {export_folder}/historical_financials.csv")

# CSV 2: DCF PROJECTIONS (All Scenarios)
projections_data = []

for scenario_name in ['bear', 'base', 'bull']:
    result = dcf_results[scenario_name]
    
    for i, year in enumerate(projection_years):
        row = {
            'scenario': scenario_name,
            'year': year,
            'revenue_bn': round(result['revenue'][i], 2),
            'operating_profit_bn': round(result['operating_profit'][i], 2),
            'fcf_bn': round(result['fcf'][i], 2),
            'discounted_fcf_bn': round(result['discounted_fcf'][i], 2)
        }
        projections_data.append(row)

projections_df = pd.DataFrame(projections_data)
projections_df.to_csv(f"{export_folder}/dcf_projections.csv", index=False)
print(f"Saved: {export_folder}/dcf_projections.csv")
# CSV 3: VALUATION SUMMARY
valuation_data = []

for scenario_name in ['bear', 'base', 'bull']:
    result = dcf_results[scenario_name]
    scenario = scenarios[scenario_name]
    
    row = {
        'scenario': scenario_name.upper(),
        'wacc_pct': round(scenario['wacc'] * 100, 2),
        'terminal_growth_pct': round(scenario['terminal_growth'] * 100, 1),
        'fcf_margin_pct': round(fcf_assumptions[scenario_name] * 100, 0),
        'sum_pv_fcf_bn': round(result['sum_pv_fcf'], 2),
        'terminal_value_bn': round(result['terminal_value'], 2),
        'pv_terminal_value_bn': round(result['discounted_terminal_value'], 2),
        'enterprise_value_bn': round(result['enterprise_value'], 2),
        'equity_value_bn': round(result['equity_value'], 2),
        'implied_price_p': round(result['implied_price'], 0),
        'current_price_p': current_price,
        'upside_pct': round((result['implied_price'] / current_price - 1) * 100, 1)
    }
    valuation_data.append(row)

# Add weighted average row
weighted_price = (0.25 * dcf_results['bear']['implied_price'] + 
                  0.50 * dcf_results['base']['implied_price'] + 
                  0.25 * dcf_results['bull']['implied_price'])

valuation_data.append({
    'scenario': 'WEIGHTED',
    'wacc_pct': '-',
    'terminal_growth_pct': '-',
    'fcf_margin_pct': '-',
    'sum_pv_fcf_bn': '-',
    'terminal_value_bn': '-',
    'pv_terminal_value_bn': '-',
    'enterprise_value_bn': '-',
    'equity_value_bn': '-',
    'implied_price_p': round(weighted_price, 0),
    'current_price_p': current_price,
    'upside_pct': round((weighted_price / current_price - 1) * 100, 1)
})

valuation_df = pd.DataFrame(valuation_data)
valuation_df.to_csv(f"{export_folder}/valuation_summary.csv", index=False)
print(f"Saved: {export_folder}/valuation_summary.csv")

# CSV 4: SENSITIVITY ANALYSIS
wacc_range = [0.08, 0.09, 0.10, 0.11, 0.12]
tg_range = [0.015, 0.02, 0.025, 0.03, 0.035]

sensitivity_rows = []

for tg in tg_range:
    row = {'terminal_growth_pct': f"{tg*100:.1f}%"}
    
    for w in wacc_range:
        # Recalculate price for this WACC/TG combo using base case FCFs
        base_fcfs = dcf_results['base']['fcf']
        
        # Discount FCFs at this WACC
        pv_fcfs = sum(fcf / ((1 + w) ** (i+1)) for i, fcf in enumerate(base_fcfs))
        
        # Terminal value
        final_fcf = base_fcfs[-1]
        tv = (final_fcf * (1 + tg)) / (w - tg)
        pv_tv = tv / ((1 + w) ** 5)
        
        # Enterprise value and price
        ev = pv_fcfs + pv_tv
        equity = ev - net_debt_bn
        price = (equity / shares_outstanding_bn) * 100
        
        row[f'wacc_{int(w*100)}pct'] = round(price, 0)
    
    sensitivity_rows.append(row)

sensitivity_df = pd.DataFrame(sensitivity_rows)
sensitivity_df.to_csv(f"{export_folder}/sensitivity_analysis.csv", index=False)
print(f"Saved: {export_folder}/sensitivity_analysis.csv")

# CSV 5: MODEL INPUTS
inputs_data = [
    # WACC Components
    {'category': 'WACC', 'input': 'Beta', 'value': '1.17', 'source': 'Yahoo Finance'},
    {'category': 'WACC', 'input': 'Risk-Free Rate', 'value': '4.6%', 'source': 'UK 10Y Gilt (March 2026)'},
    {'category': 'WACC', 'input': 'Equity Risk Premium', 'value': '5.0%', 'source': 'Damodaran'},
    {'category': 'WACC', 'input': 'Cost of Equity', 'value': '10.4%', 'source': 'CAPM: Rf + β(Rm-Rf)'},
    {'category': 'WACC', 'input': 'Cost of Debt (pre-tax)', 'value': '7.1%', 'source': 'Interest / Total Debt'},
    {'category': 'WACC', 'input': 'Tax Rate', 'value': '25%', 'source': 'UK Corporate Tax'},
    {'category': 'WACC', 'input': 'Equity Weight', 'value': '95.9%', 'source': 'Market Cap / (MC + Debt)'},
    {'category': 'WACC', 'input': 'Debt Weight', 'value': '4.1%', 'source': 'Debt / (MC + Debt)'},
    {'category': 'WACC', 'input': 'Base WACC', 'value': '10.21%', 'source': 'Calculated'},
    
    # Valuation Inputs
    {'category': 'Valuation', 'input': 'Shares Outstanding', 'value': f"{shares_outstanding_bn:.2f}bn", 'source': 'Yahoo Finance'},
    {'category': 'Valuation', 'input': 'Net Debt', 'value': f"£{net_debt_bn:.2f}bn", 'source': 'Total Debt - Cash'},
    {'category': 'Valuation', 'input': 'Current Share Price', 'value': f"{current_price}p", 'source': 'Yahoo Finance'},
    
    # Base Year Data
    {'category': 'Base Year (2025)', 'input': 'Total Revenue', 'value': f"£{total_revenue:.2f}bn", 'source': 'Annual Report'},
    {'category': 'Base Year (2025)', 'input': 'Free Cash Flow', 'value': '£3.58bn', 'source': 'Annual Report'},
    {'category': 'Base Year (2025)', 'input': 'FCF Margin', 'value': '17.9%', 'source': 'FCF / Revenue'},
    
    # Scenario Assumptions
    {'category': 'Bear Case', 'input': 'WACC', 'value': '12.21%', 'source': 'Base + 2.0pp recession premium'},
    {'category': 'Bear Case', 'input': 'FCF Margin', 'value': '15%', 'source': 'Margin compression'},
    {'category': 'Bear Case', 'input': 'Terminal Growth', 'value': '2.0%', 'source': 'Inflation only'},
    {'category': 'Bear Case', 'input': 'Momentum Factor', 'value': '0.4', 'source': '40% of historical CAGR'},
    
    {'category': 'Base Case', 'input': 'WACC', 'value': '10.21%', 'source': 'No adjustment'},
    {'category': 'Base Case', 'input': 'FCF Margin', 'value': '18%', 'source': 'Maintain 2025 level'},
    {'category': 'Base Case', 'input': 'Terminal Growth', 'value': '2.5%', 'source': 'Inflation + 0.5%'},
    {'category': 'Base Case', 'input': 'Momentum Factor', 'value': '0.7', 'source': '70% of historical CAGR'},
    
    {'category': 'Bull Case', 'input': 'WACC', 'value': '8.71%', 'source': 'Base - 1.5pp (lower risk)'},
    {'category': 'Bull Case', 'input': 'FCF Margin', 'value': '20%', 'source': 'Operating leverage'},
    {'category': 'Bull Case', 'input': 'Terminal Growth', 'value': '3.0%', 'source': 'Inflation + aerospace growth'},
    {'category': 'Bull Case', 'input': 'Momentum Factor', 'value': '1.0', 'source': '100% of historical CAGR'},
    
    # Macro Assumptions
    {'category': 'Macro', 'input': 'UK GDP Growth 2026', 'value': '1.3%', 'source': 'IMF WEO Jan 2026'},
    {'category': 'Macro', 'input': 'UK GDP Growth 2027', 'value': '1.5%', 'source': 'IMF WEO Jan 2026'},
    {'category': 'Macro', 'input': 'UK GDP Growth 2028-30', 'value': '1.4%', 'source': 'IMF WEO Jan 2026'},
    {'category': 'Macro', 'input': 'UK Inflation Target', 'value': '2.0%', 'source': 'Bank of England'},
]

inputs_df = pd.DataFrame(inputs_data)
inputs_df.to_csv(f"{export_folder}/model_inputs.csv", index=False)
print(f"Saved: {export_folder}/model_inputs.csv")

# CSV 6: SEGMENT GROWTH RATES
growth_data = []

for seg in segment_names:
    hist_cagr = historical_cagr[seg]
    
    for scenario_name in ['bear', 'base', 'bull']:
        scenario = scenarios[scenario_name]
        momentum = momentum_factors[scenario_name]
        year1_growth = scenario['growth'][seg][0]  # First year growth
        
        growth_data.append({
            'segment': seg,
            'scenario': scenario_name.upper(),
            'historical_cagr_pct': round(hist_cagr * 100, 1),
            'momentum_factor': momentum,
            'year1_growth_pct': round(year1_growth * 100, 1)
        })

growth_df = pd.DataFrame(growth_data)
growth_df.to_csv(f"{export_folder}/segment_growth.csv", index=False)
print(f"Saved: {export_folder}/segment_growth.csv")

# -----------------------------------------------------------------------------
# SUMMARY
# -----------------------------------------------------------------------------
print("ALL CSVs EXPORTED SUCCESSFULLY")
print(f"\nFiles saved to: {export_folder}/")
print("  1. historical_financials.csv  — Segment data 2020-2025")
print("  2. dcf_projections.csv        — Revenue/FCF by year & scenario")
print("  3. valuation_summary.csv      — Implied prices & upside")
print("  4. sensitivity_analysis.csv   — WACC vs Terminal Growth matrix")
print("  5. model_inputs.csv           — All assumptions with sources")
print("  6. segment_growth.csv         — CAGR & growth by segment")
print("\nReady for Streamlit! ")