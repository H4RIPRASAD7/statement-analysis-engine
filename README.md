# Automated Financial Statement Analysis Engine

Parses the three financial statements for any listed company and runs the
full ratio toolkit automatically:

1. **Profitability** — EBIT margin, net margin, ROE, ROA
2. **Liquidity & leverage** — current ratio, debt/equity
3. **Efficiency** — asset turnover, FCF conversion
4. **DuPont decomposition** — ROE = net margin × asset turnover ×
   equity multiplier
5. **Automatic anomaly flags** — earnings divergence, weak cash conversion,
   liquidity below 1.0x, high leverage, margin compression, accruals gap

Company name auto-fills from the ticker. Frosted glass theme with light and dark mode,
interactive Plotly ratio trends.

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Live app: https://statement-analysis-engine.streamlit.app/

## Method & limitations

- Ratios computed from reported annual statements via yfinance; statement
  line items vary by company and are matched with fallbacks
- Anomaly thresholds are rules of thumb for screening, not audit findings
- Descriptive analysis tool — not investment advice

## Stack

Python · Streamlit · Plotly · pandas · yfinance
