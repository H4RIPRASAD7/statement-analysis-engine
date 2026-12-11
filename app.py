"""Automated Financial Statement Analysis Engine — Streamlit app.

Parses the three statements for any listed company, computes liquidity /
profitability / leverage / efficiency ratios, DuPont decomposition, and
flags anomalies automatically.

Run: streamlit run app.py
"""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import yfinance as yf

GREEN, RED, AMBER, GREY = "#30d158", "#ff453a", "#ffd60a", "#98989f"

st.set_page_config(page_title="Statement Analysis Engine", layout="wide",
                   page_icon="🧾")
st.markdown("""
<style>
  .block-container {padding-top: 1.6rem; max-width: 100%;
                    padding-left: 3rem; padding-right: 3rem;}
  h1 {font-size: 2.4rem !important; letter-spacing: -0.02em;}
  [data-testid="stMetric"] {
      background: #1c1c1e; border: 1px solid #2c2c2e;
      border-radius: 16px; padding: 18px 20px;}
  [data-testid="stMetricLabel"] {color: #98989f;}
  [data-testid="stMetricValue"] {font-size: 1.9rem; font-weight: 700;}
  hr {border-color: #2c2c2e;}
</style>
""", unsafe_allow_html=True)

st.title("🧾 Financial Statement Analysis Engine")
st.caption("Liquidity · profitability · leverage · efficiency · DuPont · "
           "automatic anomaly flags — for any listed company.")

ticker = st.text_input("Ticker", "RELIANCE.NS",
                       help="e.g. RELIANCE.NS, TCS.NS, AAPL, LLOY.L")
tk = ticker.strip().upper()


@st.cache_data(ttl=3600)
def load(t):
    s = yf.Ticker(t)
    return s.info, s.income_stmt, s.balance_sheet, s.cashflow


def row(df, *names):
    for n in names:
        if n in df.index:
            return df.loc[n].dropna().sort_index()
    return pd.Series(dtype=float)


try:
    info, inc, bal, cf = load(tk)
    rev = row(inc, "Operating Revenue", "Total Revenue")
    if rev.empty:
        raise ValueError("no statements found")
except Exception as e:
    st.error(f"Could not load statements for {tk}: {e}")
    st.stop()

name = info.get("longName") or info.get("shortName") or tk
ebit = row(inc, "EBIT")
net = row(inc, "Net Income", "Net Income Common Stockholders")
assets = row(bal, "Total Assets")
equity = row(bal, "Stockholders Equity", "Common Stock Equity")
liab = row(bal, "Total Liabilities Net Minority Interest")
debt = row(bal, "Total Debt")
cash = row(bal, "Cash And Cash Equivalents", "Cash Cash Equivalents "
           "And Short Term Investments")
curr_a = row(bal, "Current Assets")
curr_l = row(bal, "Current Liabilities")
fcf = row(cf, "Free Cash Flow")
ocf = row(cf, "Operating Cash Flow")

df = pd.DataFrame({"revenue": rev, "ebit": ebit, "net": net,
                   "assets": assets, "equity": equity, "liab": liab,
                   "debt": debt, "cash": cash, "curr_a": curr_a,
                   "curr_l": curr_l, "fcf": fcf, "ocf": ocf})
df.index = [d.year for d in df.index]
df = df[~df.index.duplicated(keep="last")].sort_index()

ratios = pd.DataFrame(index=df.index)
ratios["EBIT margin %"] = df.ebit / df.revenue * 100
ratios["Net margin %"] = df.net / df.revenue * 100
ratios["ROE %"] = df.net / df.equity * 100
ratios["ROA %"] = df.net / df.assets * 100
ratios["Asset turnover"] = df.revenue / df.assets
ratios["Equity multiplier"] = df.assets / df.equity
ratios["Debt / Equity"] = df.debt / df.equity
ratios["Current ratio"] = df.curr_a / df.curr_l
ratios["FCF conversion %"] = df.fcf / df.net * 100
latest = ratios.iloc[-1]

st.markdown(f"<div style='font-size:1.6rem;font-weight:700'>{name}</div>"
            f"<div style='color:{GREY}'>{tk} · latest reported year "
            f"{df.index[-1]}</div>", unsafe_allow_html=True)
st.write("")
m = st.columns(5)
m[0].metric("Net margin", f"{latest['Net margin %']:.1f}%")
m[1].metric("ROE", f"{latest['ROE %']:.1f}%")
m[2].metric("Debt / Equity", f"{latest['Debt / Equity']:.2f}x")
m[3].metric("Current ratio",
            f"{latest['Current ratio']:.2f}x"
            if pd.notna(latest["Current ratio"]) else "n/a")
m[4].metric("FCF conversion", f"{latest['FCF conversion %']:.0f}%")

st.divider()
st.subheader("Ratio trends")
pick = st.multiselect("Ratios to chart", list(ratios.columns),
                      default=["EBIT margin %", "Net margin %", "ROE %"])
fig = go.Figure()
palette = [GREEN, AMBER, "#64d2ff", RED, "#bf5af2", "#ff9f0a"]
for i, col_name in enumerate(pick):
    fig.add_scatter(x=ratios.index, y=ratios[col_name],
                    name=col_name, mode="lines+markers",
                    line=dict(color=palette[i % len(palette)], width=3,
                              shape="spline", smoothing=0.5),
                    marker=dict(size=9, color="#000000",
                                line=dict(color=palette[i % len(palette)],
                                          width=2.5)))
fig.update_layout(template="plotly_dark", paper_bgcolor="#000000",
                  plot_bgcolor="#000000", height=440,
                  legend=dict(orientation="h", y=1.12, x=0,
                              font=dict(size=14)),
                  xaxis=dict(dtick=1, gridcolor="#1c1c1e",
                             tickfont=dict(size=13)),
                  yaxis=dict(gridcolor="#2c2c2e", tickfont=dict(size=13)),
                  margin=dict(l=10, r=10, t=60, b=10),
                  hovermode="x unified")
st.plotly_chart(fig, use_container_width=True)
st.dataframe(ratios.round(2).T, use_container_width=True)

st.divider()
st.subheader("DuPont decomposition (latest year)")
st.caption("ROE = net margin × asset turnover × equity multiplier")
d = st.columns(4)
d[0].metric("Net margin", f"{latest['Net margin %']:.1f}%")
d[1].metric("× Asset turnover", f"{latest['Asset turnover']:.2f}x")
d[2].metric("× Equity multiplier", f"{latest['Equity multiplier']:.2f}x")
d[3].metric("= ROE", f"{latest['ROE %']:.1f}%")

st.divider()
st.subheader("🚩 Automatic anomaly flags")
flags = []
rev_g = df.revenue.pct_change().iloc[-1]
net_g = df.net.pct_change().iloc[-1]
if pd.notna(rev_g) and pd.notna(net_g) and abs(net_g - rev_g) > 0.25:
    flags.append(f"Earnings divergence: revenue {rev_g:+.0%} but net "
                 f"income {net_g:+.0%} in the latest year — check "
                 f"one-offs, tax or minority interest.")
if latest["FCF conversion %"] < 50:
    flags.append(f"Weak cash conversion: FCF is only "
                 f"{latest['FCF conversion %']:.0f}% of net income — "
                 f"profits not turning into cash.")
if pd.notna(latest["Current ratio"]) and latest["Current ratio"] < 1:
    flags.append(f"Liquidity watch: current ratio "
                 f"{latest['Current ratio']:.2f}x is below 1.0 — "
                 f"short-term liabilities exceed current assets.")
if latest["Debt / Equity"] > 1.5:
    flags.append(f"High leverage: debt/equity "
                 f"{latest['Debt / Equity']:.2f}x.")
margin_drop = ratios["EBIT margin %"].diff().iloc[-1]
if pd.notna(margin_drop) and margin_drop < -2:
    flags.append(f"Margin compression: EBIT margin fell "
                 f"{abs(margin_drop):.1f}pp in the latest year.")
ocf_net = (df.ocf / df.net).iloc[-1]
if pd.notna(ocf_net) and ocf_net < 0.8:
    flags.append(f"Accruals gap: operating cash flow is "
                 f"{ocf_net:.2f}x net income — earnings quality check.")
if flags:
    for f in flags:
        st.warning(f)
else:
    st.success("No anomalies flagged on the latest statements — "
               "margins, leverage, liquidity and cash conversion "
               "all within normal bands.")
st.caption("Source: Yahoo Finance reported statements. Ratio screen, "
           "not investment advice.")
