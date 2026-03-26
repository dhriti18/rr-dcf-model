
# This creates the CSV file with Rolls-Royce segment data
# Source: Annual reports 2020-2025

import pandas as pd

segment_data = [
    # 2025 — FILL THESE IN FROM ANNUAL REPORT
    {'year': 2025, 'segment': 'Civil Aerospace', 'revenue_bn': 10.38, 'operating_profit_bn': 2.13},
    {'year': 2025, 'segment': 'Defence', 'revenue_bn': 4.77, 'operating_profit_bn': 0.689},
    {'year': 2025, 'segment': 'Power Systems', 'revenue_bn': 4.892, 'operating_profit_bn': 0.852},
    
    # 2024
    {'year': 2024, 'segment': 'Civil Aerospace', 'revenue_bn': 9.04, 'operating_profit_bn': 1.505},
    {'year': 2024, 'segment': 'Defence', 'revenue_bn': 4.52, 'operating_profit_bn': 0.644},
    {'year': 2024, 'segment': 'Power Systems', 'revenue_bn': 4.27, 'operating_profit_bn': 0.560},
    
    # 2023
    {'year': 2023, 'segment': 'Civil Aerospace', 'revenue_bn': 7.30, 'operating_profit_bn': 0.850},
    {'year': 2023, 'segment': 'Defence', 'revenue_bn': 4.10, 'operating_profit_bn': 0.562},
    {'year': 2023, 'segment': 'Power Systems', 'revenue_bn': 3.97, 'operating_profit_bn': 0.413},
    
    # 2022
    {'year': 2022, 'segment': 'Civil Aerospace', 'revenue_bn': 5.68, 'operating_profit_bn': 0.143},
    {'year': 2022, 'segment': 'Defence', 'revenue_bn': 3.66, 'operating_profit_bn': 0.432},
    {'year': 2022, 'segment': 'Power Systems', 'revenue_bn': 3.35, 'operating_profit_bn': 0.281},
    
    # 2021
    {'year': 2021, 'segment': 'Civil Aerospace', 'revenue_bn': 4.50, 'operating_profit_bn': -0.172},
    {'year': 2021, 'segment': 'Defence', 'revenue_bn': 3.37, 'operating_profit_bn': 0.457},
    {'year': 2021, 'segment': 'Power Systems', 'revenue_bn': 2.75, 'operating_profit_bn': 0.242},

    
    # 2020 (COVID crash)
    {'year': 2020, 'segment': 'Civil Aerospace', 'revenue_bn': 5.08, 'operating_profit_bn': -2.57},
    {'year': 2020, 'segment': 'Defence', 'revenue_bn': 3.366, 'operating_profit_bn': 0.448},
    {'year': 2020, 'segment': 'Power Systems', 'revenue_bn': 2.74, 'operating_profit_bn':0.178},
]

# Create DataFrame
df = pd.DataFrame(segment_data)

# Calculate margin
df['operating_margin_pct'] = round(df['operating_profit_bn'] / df['revenue_bn'] * 100, 1)

# Save to CSV
df.to_csv('segment_data.csv', index=False)

print("Created: segment_data.csv")
print(f"Rows: {len(df)}")
print("\nPreview:")
print(df[df['year'] >= 2024])