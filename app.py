import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Rolls-Royce DCF Model", layout="wide")

# Load data
historical = pd.read_csv('exports/historical_financials.csv')
projections = pd.read_csv('exports/dcf_projections.csv')
valuation = pd.read_csv('exports/valuation_summary.csv')
sensitivity = pd.read_csv('exports/sensitivity_analysis.csv')
inputs = pd.read_csv('exports/model_inputs.csv')
growth = pd.read_csv('exports/segment_growth.csv')

# Header
st.title("Rolls-Royce Holdings (RR.L)")
st.subheader("DCF Valuation Model")

# Metrics
base_row = valuation[valuation['scenario'] == 'BASE'].iloc[0]
weighted_row = valuation[valuation['scenario'] == 'WEIGHTED'].iloc[0]
current_price = base_row['current_price_p']

col1, col2, col3, col4 = st.columns(4)
col1.metric("Current Price", f"{current_price:.0f}p")
col2.metric("Base Case", f"{base_row['implied_price_p']:.0f}p", f"{base_row['upside_pct']:.0f}%")
col3.metric("Weighted", f"{weighted_row['implied_price_p']:.0f}p", f"{weighted_row['upside_pct']:.0f}%")
col4.metric("Base WACC", "10.21%")

st.divider()

# Section 1: Valuation Summary
st.header("1. Valuation Summary")

val_df = valuation[valuation['scenario'] != 'WEIGHTED']

fig = go.Figure()
fig.add_trace(go.Bar(
    x=val_df['scenario'],
    y=val_df['implied_price_p'],
    marker_color=['#e74c3c', '#3498db', '#27ae60'],
    text=val_df['implied_price_p'].apply(lambda x: f"{x:.0f}p"),
    textposition='outside'
))
fig.add_hline(y=current_price, line_dash="dash", line_color="orange",
              annotation_text=f"Current: {current_price:.0f}p")
fig.update_layout(title="Implied Share Price by Scenario", yaxis_title="Price (pence)", height=400)
st.plotly_chart(fig)

st.dataframe(valuation, hide_index=True)

st.divider()

# Section 2: Historical Data
st.header("2. Historical Data (2020-2025)")

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(historical, x='year', y='revenue_bn', color='segment',
                 title="Revenue by Segment", barmode='stack')
    st.plotly_chart(fig)

with col2:
    fig = px.line(historical, x='year', y='operating_margin_pct', color='segment',
                  title="Operating Margin Trend", markers=True)
    st.plotly_chart(fig)

st.divider()

# Section 3: Projections
st.header("3. DCF Projections (2026-2030)")

scenario = st.selectbox("Select Scenario:", ['base', 'bear', 'bull'], format_func=str.upper)
proj = projections[projections['scenario'] == scenario]

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(proj, x='year', y='revenue_bn', title=f"Revenue ({scenario.upper()})")
    st.plotly_chart(fig)

with col2:
    fig = px.bar(proj, x='year', y='fcf_bn', title=f"FCF ({scenario.upper()})",
                 color_discrete_sequence=['#27ae60'])
    st.plotly_chart(fig)

st.dataframe(proj, hide_index=True)

st.divider()

# Section 4: Sensitivity
st.header("4. Sensitivity Analysis")

st.dataframe(sensitivity, hide_index=True)

sens = sensitivity.set_index('terminal_growth_pct')
fig = px.imshow(sens.values, x=['8%', '9%', '10%', '11%', '12%'],
                y=sens.index.tolist(), color_continuous_scale='RdYlGn',
                title="Implied Price - WACC vs Terminal Growth", text_auto=True)
st.plotly_chart(fig)

st.divider()

# Section 5: Model Inputs
st.header("5. Model Inputs")

st.dataframe(inputs, hide_index=True)

st.divider()
st.caption("Built with Python, Streamlit and Plotly")