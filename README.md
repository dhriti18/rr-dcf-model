# Rolls-Royce DCF Valuation Model

A driver-based Discounted Cash Flow (DCF) model for Rolls-Royce Holdings (RR.L), built in Python with an interactive Streamlit dashboard.

## Key Findings

| Scenario | Implied Price | vs Current (1200p) |
|----------|---------------|-------------------|
| Bear | 421p | -65% |
| Base | 729p | -39% |
| Bull | 1207p | +1% |
| **Weighted** | **772p** | **-36%** |

**Conclusion:** The current market price (1200p) is only justified under Bull Case assumptions. The stock is "priced for perfection" — limited upside if expectations are met, significant downside (36-65%) if growth disappoints.

---

## Model Structure

### 1. Data Pipeline
- **Segment data** (2020-2025): Extracted from Rolls-Royce Annual Reports
- **Financial data**: Pulled live via Yahoo Finance API (beta, market cap, debt, cash)
- **Macro data**: IMF GDP forecasts, Bank of England gilt yields

### 2. WACC Calculation (10.22% base)

| Input | Value | Source |
|-------|-------|--------|
| Beta | 1.17 | Yahoo Finance |
| Risk-Free Rate | 4.6% | UK 10-year gilt |
| Equity Risk Premium | 5.0% | Damodaran |
| Cost of Equity | 10.4% | CAPM formula |
| Cost of Debt | 7.1% | Interest Expense / Total Debt |
| Tax Rate | 25% | UK corporate tax |
| Equity Weight | 95.9% | Market Cap / Total Capital |

### 3. Growth Projections (Mean Reversion)

**Why mean reversion?** No company can grow at 22% forever — it would eventually be bigger than the entire economy. High growth rates must decay toward GDP growth.

**Formula:**
```
Growth(year) = (Historical CAGR x Momentum x Decay Weight) + (GDP x (1 - Decay Weight))
```

**Historical CAGR (2022-2025):**
- Civil Aerospace: 22.3%
- Defence: 9.2%
- Power Systems: 13.5%

*Why 2022-2025? Because 2020-21 were COVID years (distorted data).*

**Momentum Factors:**
| Scenario | Factor | Reasoning |
|----------|--------|-----------|
| Bear | 0.4 | Recession kills growth — only 40% of momentum continues |
| Base | 0.7 | Normal slowdown — 70% continues |
| Bull | 1.0 | Full tailwinds — 100% continues |

### 4. Margin Projections

**Margin caps based on peer benchmarks:**
| Segment | Cap | Peer Reference |
|---------|-----|----------------|
| Civil Aerospace | 26% | Safran ~25% |
| Defence | 18% | BAE ~11%, Lockheed ~13% |
| Power Systems | 22% | Caterpillar ~20% |

### 5. FCF Conversion

**Why FCF Margin method?** The traditional NOPAT method ignores Depreciation (non-cash expense). Using actual 2025 FCF margin (17.9%) is simpler and more accurate.

| Scenario | FCF Margin | Reasoning |
|----------|------------|-----------|
| Bear | 15% | Margin compression, higher capex |
| Base | 18% | Maintain 2025 level |
| Bull | 20% | Operating leverage kicks in |

### 6. Terminal Value (Gordon Growth Model)
```
Terminal Value = FCF(2030) x (1 + g) / (WACC - g)
```

| Scenario | Terminal Growth | Reasoning |
|----------|-----------------|-----------|
| Bear | 2.0% | Inflation only |
| Base | 2.5% | Inflation + 0.5% real |
| Bull | 3.0% | Inflation + aerospace structural growth |

### 7. Scenario WACC Adjustments

| Scenario | Adjustment | Final WACC | Reasoning |
|----------|------------|------------|-----------|
| Bear | +2.0pp | 12.22% | Higher risk premium in recession |
| Base | None | 10.22% | Current calculated rate |
| Bull | -1.5pp | 8.72% | Lower risk with proven execution |

---

## Why This Model Stands Out vs Excel

1. **Automated data pipeline** — No copy-paste errors
2. **Driver-based assumptions** — Every number traces to real data
3. **Mean reversion** — Sophisticated growth decay, not linear step-down
4. **Margin caps** — Prevents fantasy projections
5. **Programmatic sensitivity analysis** — Generate any matrix instantly
6. **Interactive dashboard** — Stakeholders can explore scenarios themselves
7. **Full audit trail** — Every assumption documented with sources

---

## Files

| File | Description |
|------|-------------|
| `dcf_model.py` | Main model — WACC, projections, DCF calculation |
| `app.py` | Streamlit dashboard |
| `segment_data.csv` | Historical segment data (2020-2025) |
| `exports/` | Output CSVs for dashboard |
| `requirements.txt` | Python dependencies |

---

## Run Locally
```bash
pip install -r requirements.txt
python dcf_model.py        # Run the model
streamlit run app.py       # Launch dashboard
```

---

## Data Sources

| Data | Source |
|------|--------|
| Stock data | Yahoo Finance API |
| Segment financials | Rolls-Royce Annual Reports |
| GDP forecasts | IMF World Economic Outlook |
| Risk-free rate | UK 10-year gilt yield |
| Equity risk premium | Damodaran (NYU Stern) |

---

## Author

Built as a portfolio project demonstrating financial modelling, Python, and data visualisation skills.
