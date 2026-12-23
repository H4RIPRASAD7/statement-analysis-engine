"""Shared look, matched to Ghost Capital: wolf logo, glass bars and cards,
light and dark mode, chips, market strip. Styling only, no calculations.
The same file is used in all three finance tools.
"""
import html
from datetime import datetime, time, timedelta, timezone
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pandas as pd
import streamlit as st

WOLF = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><polygon points="14,3 10,22 20,16" fill="#3b4656" stroke="#3b4656" stroke-width="0.4" stroke-linejoin="round"/><polygon points="50,3 54,22 44,16" fill="#323c4a" stroke="#323c4a" stroke-width="0.4" stroke-linejoin="round"/><polygon points="14,3 20,16 26,18" fill="#7f8ea3" stroke="#7f8ea3" stroke-width="0.4" stroke-linejoin="round"/><polygon points="50,3 44,16 38,18" fill="#6f7e93" stroke="#6f7e93" stroke-width="0.4" stroke-linejoin="round"/><polygon points="16,9 19,15 23,16" fill="#1c232d" stroke="#1c232d" stroke-width="0.4" stroke-linejoin="round"/><polygon points="48,9 45,15 41,16" fill="#1c232d" stroke="#1c232d" stroke-width="0.4" stroke-linejoin="round"/><polygon points="20,16 26,18 32,20 32,31 22,27" fill="#5d6b7e" stroke="#5d6b7e" stroke-width="0.4" stroke-linejoin="round"/><polygon points="44,16 38,18 32,20 32,31 42,27" fill="#525f71" stroke="#525f71" stroke-width="0.4" stroke-linejoin="round"/><polygon points="10,22 20,16 22,27" fill="#4a5668" stroke="#4a5668" stroke-width="0.4" stroke-linejoin="round"/><polygon points="54,22 44,16 42,27" fill="#414c5c" stroke="#414c5c" stroke-width="0.4" stroke-linejoin="round"/><polygon points="10,22 22,27 6,33" fill="#b9c4d2" stroke="#b9c4d2" stroke-width="0.4" stroke-linejoin="round"/><polygon points="54,22 42,27 58,33" fill="#a3afbf" stroke="#a3afbf" stroke-width="0.4" stroke-linejoin="round"/><polygon points="6,33 22,27 18,44" fill="#96a4b6" stroke="#96a4b6" stroke-width="0.4" stroke-linejoin="round"/><polygon points="58,33 42,27 46,44" fill="#828fa1" stroke="#828fa1" stroke-width="0.4" stroke-linejoin="round"/><polygon points="22,27 32,31 32,44 26,43" fill="#e3e9f0" stroke="#e3e9f0" stroke-width="0.4" stroke-linejoin="round"/><polygon points="42,27 32,31 32,44 38,43" fill="#ccd5e0" stroke="#ccd5e0" stroke-width="0.4" stroke-linejoin="round"/><polygon points="18,44 22,27 26,43" fill="#5d6b7e" stroke="#5d6b7e" stroke-width="0.4" stroke-linejoin="round"/><polygon points="46,44 42,27 38,43" fill="#525f71" stroke="#525f71" stroke-width="0.4" stroke-linejoin="round"/><polygon points="18,44 26,43 32,60" fill="#3b4656" stroke="#3b4656" stroke-width="0.4" stroke-linejoin="round"/><polygon points="46,44 38,43 32,60" fill="#323c4a" stroke="#323c4a" stroke-width="0.4" stroke-linejoin="round"/><polygon points="26,43 32,44 32,60" fill="#b9c4d2" stroke="#b9c4d2" stroke-width="0.4" stroke-linejoin="round"/><polygon points="38,43 32,44 32,60" fill="#a3afbf" stroke="#a3afbf" stroke-width="0.4" stroke-linejoin="round"/><polygon points="20,25 27,26 23,28" fill="#5aa9ff" stroke="#5aa9ff" stroke-width="0.4" stroke-linejoin="round"/><polygon points="44,25 37,26 41,28" fill="#5aa9ff" stroke="#5aa9ff" stroke-width="0.4" stroke-linejoin="round"/><polygon points="28,43 36,43 32,48" fill="#1c232d" stroke="#1c232d" stroke-width="0.4" stroke-linejoin="round"/></svg>"""
FONT = '"Inter", "Segoe UI", system-ui, -apple-system, sans-serif'

DARK = SimpleNamespace(
    name="dark", bg="#080c13", panel="#0f1520", text="#dae2ed", dim="#8999b0",
    faint="#74849d", line="#2a374b", up="#16c784", down="#ea3943",
    warn="#f0b90b", acc="#7c9ccc", bar="#3f5f8e",
    grid="rgba(124,156,204,0.10)", glass="rgba(17,24,36,0.62)",
    strong="rgba(14,20,31,0.86)", edge="rgba(140,170,215,0.13)",
    shine="rgba(255,255,255,0.05)", shadow="rgba(0,0,0,0.75)",
    field="rgba(6,10,16,0.55)", sel="rgba(124,156,204,0.16)",
    glow="rgba(124,156,204,0.24)", glow2="rgba(92,122,182,0.16)",
    series=["#7c9ccc", "#16c784", "#f0b90b", "#b79ae0", "#5cc3d6", "#ea3943"],
    heat=[[0, "#5c1f2b"], [0.35, "#3a2836"], [0.55, "#1d2b42"],
          [0.8, "#17594c"], [1, "#12835b"]])
LIGHT = SimpleNamespace(
    name="light", bg="#e7ecf3", panel="#f8fafc", text="#18202b",
    dim="#526072", faint="#667386", line="#c9d1dc", up="#0b7f58",
    down="#d1293a", warn="#a86a00", acc="#3f6aa6", bar="#7f9dc6",
    grid="rgba(40,70,110,0.10)", glass="rgba(255,255,255,0.68)",
    strong="rgba(255,255,255,0.92)", edge="rgba(30,55,90,0.11)",
    shine="rgba(255,255,255,0.9)", shadow="rgba(30,50,80,0.35)",
    field="rgba(255,255,255,0.85)", sel="rgba(63,106,166,0.12)",
    glow="rgba(63,106,166,0.16)", glow2="rgba(63,106,166,0.10)",
    series=["#3f6aa6", "#0b9466", "#a86a00", "#7a55b5", "#1d8397", "#d1293a"],
    heat=[[0, "#f1b9bf"], [0.35, "#f3dcdf"], [0.55, "#e4eaf3"],
          [0.8, "#bfe3d5"], [1, "#86cdb0"]])

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
:root { VARS --ease: cubic-bezier(0.23, 1, 0.32, 1); }
.stApp { color: var(--text); background:
  radial-gradient(1100px 620px at 8% -12%, var(--glow), transparent 62%),
  radial-gradient(900px 640px at 105% 112%, var(--glow2), transparent 60%),
  var(--bg); }
.stApp, .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label, .stApp input,
.stApp button, .stApp .lk, .stApp .lk div { font-family: FONT_STACK; }
.stApp h3, .stApp label, .stApp label p, .stApp input { color: var(--text) !important; }
.stApp h3 { font-size: 1.2rem; font-weight: 600; letter-spacing: -0.01em; padding: 0.4rem 0; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: var(--dim) !important; opacity: 1; }
.block-container { max-width: 1240px; padding: 6.6rem 2rem 3rem; }
hr { border-color: var(--edge) !important; margin: 1.2rem 0 !important; }

/* top bar and market strip */
[data-testid="stHeader"] { background: transparent; height: 48px; min-height: 48px; pointer-events: none; }
[data-testid="stHeader"] button, [data-testid="stHeader"] a { pointer-events: auto; color: var(--dim); }
.lk-top { position: fixed; inset: 0 0 auto 0; z-index: 90; background: var(--strong);
  border-bottom: 1px solid var(--edge);
  -webkit-backdrop-filter: blur(18px) saturate(150%); backdrop-filter: blur(18px) saturate(150%); }
.lk-row { display: flex; align-items: center; max-width: 1240px; margin: 0 auto; padding: 0 2rem; }
.lk-brand { height: 48px; gap: 10px; }
.lk-brand svg { width: 28px; height: 28px; flex: none; }
.lk-title { font-size: 1rem; font-weight: 600; letter-spacing: -0.01em; white-space: nowrap; }
.lk-title b { color: var(--acc); font-weight: 600; }
.lk-strip { height: 34px; gap: 22px; font-size: 0.8rem; color: var(--faint);
  border-top: 1px solid var(--edge); white-space: nowrap; overflow-x: auto;
  scrollbar-width: none; padding-right: 5rem; }
.lk-strip span { display: inline-flex; align-items: center; gap: 6px; }
.lk-strip i { width: 6px; height: 6px; border-radius: 50%; background: var(--faint); }
.lk-strip .on i { background: var(--up); } .lk-strip b { color: var(--dim); font-weight: 500; }
.lk-strip .on b { color: var(--text); }
.st-key-lk_theme { position: fixed; top: 50px; right: max(1rem, calc(50vw - 590px)); z-index: 95; width: auto; }
.st-key-lk_theme button { width: 30px; height: 30px; min-height: 30px; padding: 0; border-radius: 50%;
  background: var(--strong); border: 1px solid var(--line); color: var(--dim); }

/* headline */
.lk-sub { color: var(--dim); font-size: 0.92rem; padding-bottom: 12px; }
[data-testid="stTooltipIcon"] svg { stroke: var(--faint) !important; }
.lk-name { font-size: 1.1rem; font-weight: 600; color: var(--dim); }
.lk-big { font-size: 2.8rem; font-weight: 700; letter-spacing: -0.03em; line-height: 1.15; }
.lk-unit { font-size: 1.1rem; font-weight: 500; letter-spacing: 0; color: var(--dim); }
.lk-chg { font-size: 1rem; font-weight: 600; }
.lk-note { color: var(--dim); font-weight: 400; }
.lk-big, .lk-chg, .lk-tbl { font-variant-numeric: tabular-nums; }

/* glass cards */
[data-testid="stMetric"], [data-testid="stPlotlyChart"], .lk-card {
  background: var(--glass); border: 1px solid var(--edge); border-radius: 16px;
  -webkit-backdrop-filter: blur(16px) saturate(140%); backdrop-filter: blur(16px) saturate(140%);
  box-shadow: inset 0 1px 0 var(--shine), 0 12px 32px -18px var(--shadow); }
[data-testid="stMetric"] { padding: 16px 18px; }
[data-testid="stHorizontalBlock"]:has([data-testid="stMetricDelta"]) [data-testid="stMetric"] { min-height: 118px; }
[data-testid="stMetricDelta"] { background: var(--sel) !important; }
.lk-hero { padding: 6px 0 16px; }
[data-testid="stPlotlyChart"] { overflow: hidden; }
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p { color: var(--dim) !important; }
[data-testid="stMetricValue"] { color: var(--text); font-size: 1.5rem; font-weight: 600;
  letter-spacing: -0.02em; font-variant-numeric: tabular-nums; }

/* tables */
.lk-card { overflow-x: auto; margin-bottom: 1rem; }
.lk-tbl { width: 100%; border-collapse: collapse; font-size: 0.88rem; margin: 0 !important; }
.stApp .lk-tbl th, .stApp .lk-tbl td { border: 0; border-bottom: 1px solid var(--edge);
  padding: 10px 16px; text-align: right; white-space: nowrap; color: var(--text); }
.stApp .lk-tbl th { color: var(--faint); font-size: 0.75rem; font-weight: 500;
  text-transform: uppercase; letter-spacing: .04em; }
.stApp .lk-tbl th:first-child, .stApp .lk-tbl td:first-child { text-align: left; }
.stApp .lk-tbl tr:last-child td { border-bottom: 0; }
.lk-tbl tbody tr:hover { background: var(--sel); }
.lk-tbl .up { background: color-mix(in srgb, var(--up) 7%, transparent); }
.lk-tbl .down { background: color-mix(in srgb, var(--down) 7%, transparent); }

/* flags */
.lk-flag { display: flex; gap: 12px; padding: 14px 18px; margin-bottom: 10px; line-height: 1.5; }
.lk-flag i { width: 8px; height: 8px; margin-top: 8px; border-radius: 50%; flex: none; background: var(--c); }
.lk-flag { border-color: color-mix(in srgb, var(--c) 38%, transparent); }

/* inputs and chips */
[data-baseweb="input"], [data-testid="stTextInputRootElement"] { border-radius: 10px !important;
  border-color: var(--line) !important; background: var(--field) !important; }
[data-baseweb="input"] > div, .stApp input { background: transparent !important; }
[data-baseweb="input"]:focus-within, [data-testid="stTextInputRootElement"]:focus-within { border-color: var(--acc) !important; }
[data-testid="stSliderThumbValue"] { color: var(--acc) !important; }
[data-testid="stSliderTickBar"] { color: var(--faint); }
.stApp [data-testid="stButtonGroup"] button { border-radius: 999px !important;
  background: var(--field) !important; border: 1px solid var(--line) !important; color: var(--dim) !important; }
.stApp [data-testid="stButtonGroup"] button p { color: inherit !important; }
.stApp [data-testid="stButtonGroup"] button:hover { color: var(--text) !important; border-color: var(--faint) !important; }
.stApp [data-testid="stButtonGroup"] button:is([aria-checked="true"], [aria-pressed="true"], [data-testid$="Active"], [data-selected="true"]) {
  background: var(--sel) !important; border-color: var(--acc) !important; color: var(--text) !important; }

/* feel */
.stApp button { transition: transform 160ms var(--ease), background-color 150ms ease,
  border-color 150ms ease, color 150ms ease; }
.stApp button:active { transform: scale(0.97); }
.stApp button:focus-visible { outline: 2px solid var(--acc); outline-offset: 2px; box-shadow: none; }
@keyframes lk-shimmer { from { background-position: -400px 0; } to { background-position: 400px 0; } }
.lk-skel { height: 104px; margin-bottom: 14px; border-radius: 16px; background-size: 800px 100%;
  background-image: linear-gradient(90deg, var(--glass) 0, var(--sel) 160px, var(--glass) 320px);
  animation: lk-shimmer 1.4s linear infinite; }
.lk-skel.tall { height: 380px; }
@media (prefers-reduced-motion: reduce) {
  .lk-skel { animation: none; } .stApp button:active { transform: none; } }
@media (max-width: 640px) {
  .block-container { padding: 6.2rem 1rem 2rem; } .lk-row { padding-left: 1rem; }
  .lk-big { font-size: 2.2rem; } .lk-title { font-size: 0.9rem; }
  [data-testid="stHorizontalBlock"] [data-testid="stMetric"] { min-height: 0 !important; }
  .lk-strip { mask-image: linear-gradient(90deg, #000 calc(100% - 96px), transparent calc(100% - 56px)); } }
</style>
"""

# Regular weekday hours in local time. Public holidays are not modelled.
MARKETS = [("London", "Europe/London", time(8), time(16, 30)),
           ("New York", "America/New_York", time(9, 30), time(16)),
           ("India", "Asia/Kolkata", time(9, 15), time(15, 30))]


def _until(delta):
    mins = max(0, int(delta.total_seconds() // 60))
    d, h, m = mins // 1440, mins % 1440 // 60, mins % 60
    return f"{d}d {h}h" if d else f"{h}h {m}m" if h else f"{m}m"


def market_strip(now=None):
    now = now or datetime.now(timezone.utc)
    out = "Markets"
    for label, zone, opens, closes in MARKETS:
        tz = ZoneInfo(zone)
        local = now.astimezone(tz)
        day = local.date()
        start = datetime.combine(day, opens, tz)
        end = datetime.combine(day, closes, tz)
        is_open = local.weekday() < 5 and start <= local < end
        if is_open:
            text = f"open, closes in {_until(end - now)}"
        else:
            while start <= local or start.weekday() > 4:
                day += timedelta(days=1)
                start = datetime.combine(day, opens, tz)
            text = f"opens in {_until(start - now)}"
        out += (f'<span class="{"on" if is_open else ""}" title="Regular '
                f'weekday hours, holidays not included"><i></i>'
                f'<b>{label}</b>{text}</span>')
    return out


def _is_light():
    return st.query_params.get("theme") == "light"


def _flip():
    st.query_params["theme"] = "dark" if _is_light() else "light"


def header(first, rest, subtitle):
    """Draw the top bar and return the active colours."""
    c = LIGHT if _is_light() else DARK
    names = ("bg text dim faint line up down warn acc glass strong edge "
             "shine shadow field sel glow glow2").split()
    css = CSS.replace("VARS", " ".join(f"--{n}: {getattr(c, n)};" for n in names))
    st.markdown(css.replace("FONT_STACK", FONT)
                + f"<style>:root {{ color-scheme: {c.name}; }}"
                + ('[data-testid="stMetricDelta"] { filter: brightness(0.55); '
                   'background: transparent !important; padding-left: 0; }'
                   if c is LIGHT else "") + "</style>",
                unsafe_allow_html=True)
    st.markdown(
        f'<div class="lk lk-top"><div class="lk-row lk-brand">{WOLF}'
        f'<div class="lk-title">{first} <b>{rest}</b></div></div>'
        f'<div class="lk-row lk-strip">{market_strip()}</div></div>'
        f'<div class="lk lk-sub">{subtitle}</div>', unsafe_allow_html=True)
    st.button("", key="lk_theme", on_click=_flip,
              help="Switch between light and dark",
              icon=":material/dark_mode:" if c is LIGHT else ":material/light_mode:")
    return c


def hero(c, name, big=None, unit="", change="", up=True, note=""):
    """Company name with an optional headline number and change."""
    out = f'<div class="lk lk-hero"><div class="lk-name">{html.escape(name)}</div>'
    if big is not None:
        out += f'<div class="lk-big">{big} <span class="lk-unit">{unit}</span></div>'
    chg = (f'<span style="color:{c.up if up else c.down}">'
           f'{"▲" if up else "▼"} {change}</span> ' if change else "")
    st.markdown(out + f'<div class="lk-chg">{chg}<span class="lk-note">'
                f'{html.escape(note)}</span></div></div>', unsafe_allow_html=True)


def skeleton():
    """Shimmer placeholder while data loads. Call .empty() on the result."""
    slot = st.empty()
    slot.markdown('<div class="lk"><div class="lk-skel"></div>'
                  '<div class="lk-skel tall"></div></div>', unsafe_allow_html=True)
    return slot


def chart(c, fig, **layout):
    """Apply the shared chart look and draw it."""
    fig.update_layout(
        template="plotly_white" if c is LIGHT else "plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT, color=c.dim, size=13),
        hoverlabel=dict(bgcolor=c.panel, bordercolor=c.line,
                        font=dict(color=c.text)))
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(gridcolor=c.grid, zeroline=False)
    fig.update_layout(**layout)
    st.plotly_chart(fig, width="stretch", theme=None,
                    config={"displayModeBar": False})


def table(df, tints=()):
    """Glass table. The first column is left aligned; tints: up/down per row."""
    def cell(v, whole):
        if isinstance(v, str):
            return html.escape(v)
        if pd.isna(v):
            return "n/a"
        return f"{v:,.0f}" if whole else f"{v:,.2f}"
    cols = [df.iloc[:, i] for i in range(df.shape[1])]
    whole = [all(isinstance(v, str) or pd.isna(v) or float(v).is_integer()
                 for v in col) for col in cols]
    head = "".join(f"<th>{html.escape(str(n))}</th>" for n in df.columns)
    body = ""
    for r in range(len(df)):
        tint = tints[r] if r < len(tints) else ""
        body += f'<tr class="{tint}">' + "".join(
            f"<td>{cell(col.iloc[r], w)}</td>" for col, w in zip(cols, whole)) + "</tr>"
    st.markdown(f'<div class="lk lk-card"><table class="lk-tbl"><thead><tr>{head}'
                f'</tr></thead><tbody>{body}</tbody></table></div>',
                unsafe_allow_html=True)


def flag(text, good=False):
    st.markdown(f'<div class="lk lk-card lk-flag" style="--c:var(--'
                f'{"up" if good else "warn"})"><i></i><div>{html.escape(text)}'
                f'</div></div>', unsafe_allow_html=True)
