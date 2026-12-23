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

import look

st.set_page_config(page_title="Statement Analysis Engine", layout="wide",
                   page_icon=look.WOLF)
C = look.header("Statement Analysis", "Engine",
                "Ratios · DuPont · automatic anomaly flags, for any listed company")

ticker = st.text_input("Ticker", "RELIANCE.NS",
                       help="e.g. RELIANCE.NS, TCS.NS, AAPL, LLOY.L")
tk = ticker.strip().upper()


@st.cache_data(ttl=3600, show_spinner=False)
def load(t):
    s = yf.Ticker(t)
    return s.info, s.income_stmt, s.balance_sheet, s.cashflow


def row(df, *names):
    for n in names:
        if n in df.index:
            return df.loc[n].dropna().sort_index()
    return pd.Series(dtype=float)


loading = look.skeleton()
try:
    info, inc, bal, cf = load(tk)
    rev = row(inc, "Operating Revenue", "Total Revenue")
    if rev.empty:
        raise ValueError("no statements found")
except Exception as e:
    loading.empty()
    st.error(f"Could not load statements for {tk}: {e}")
    st.stop()
loading.empty()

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

look.hero(C, name, note=f"{tk} · latest reported year {df.index[-1]}")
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
pick = st.pills("Ratios to chart", list(ratios.columns),
                selection_mode="multi",
                default=["EBIT margin %", "Net margin %", "ROE %"])
fig = go.Figure()
palette = C.series
for i, col_name in enumerate(pick):
    fig.add_scatter(x=ratios.index, y=ratios[col_name],
                    name=col_name, mode="lines+markers",
                    line=dict(color=palette[i % len(palette)], width=2.5,
                              shape="spline", smoothing=0.5),
                    marker=dict(size=8, color=C.panel,
                                line=dict(color=palette[i % len(palette)],
                                          width=2.5)))
fig.update_xaxes(dtick=1)
look.chart(C, fig, height=440, margin=dict(l=60, r=24, t=24, b=84),
           legend=dict(orientation="h", y=-0.12, x=0), showlegend=True,
           hovermode="x unified")
look.table(ratios.round(2).T.rename_axis("Ratio").reset_index())

st.divider()
st.subheader("DuPont decomposition (latest year)")
st.caption("ROE = net margin × asset turnover × equity multiplier")
d = st.columns(4)
d[0].metric("Net margin", f"{latest['Net margin %']:.1f}%")
d[1].metric("× Asset turnover", f"{latest['Asset turnover']:.2f}x")
d[2].metric("× Equity multiplier", f"{latest['Equity multiplier']:.2f}x")
d[3].metric("= ROE", f"{latest['ROE %']:.1f}%")

st.divider()
st.subheader("Automatic anomaly flags")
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
        look.flag(f)
else:
    look.flag("No anomalies flagged on the latest statements: "
              "margins, leverage, liquidity and cash conversion "
              "all within normal bands.", good=True)
st.caption("Source: Yahoo Finance reported statements. Ratio screen, "
           "not investment advice.")
