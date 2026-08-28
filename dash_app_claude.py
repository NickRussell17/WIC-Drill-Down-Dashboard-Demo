#!/usr/bin/env python3
"""
Ledger — Revenue by Channel, as a Plotly Dash app.

This is a Dash port of the standalone HTML/jQuery dashboard: same dark
"ledger" visual design, same interactions (click a legend row or a donut
slice to isolate a channel, switch time ranges, sort the table) — but every
piece of state now lives in dcc.Store and is driven by real Python callbacks
instead of jQuery DOM manipulation.

Setup:
    pip install dash plotly

Run:
    python3 dash_app.py
    -> open http://127.0.0.1:8050 in your browser
"""

import random
from dash import Dash, dcc, html, Input, Output, State, ALL, ctx, dash_table
from dash.dash_table.Format import Format, Group, Scheme, Sign, Symbol
import plotly.graph_objects as go

# ----------------------------------------------------------------------
# Design tokens (mirrors the HTML/CSS version's :root variables)
# ----------------------------------------------------------------------
COLORS = {
    "bg": "#0A0D12",
    "surface": "#12161D",
    "surface2": "#1B212B",
    "border": "#262D39",
    "text": "#ECE9E1",
    "muted": "#8A93A3",
    "gold": "#D4A72C",
    "emerald": "#34D399",
    "violet": "#9B8CFA",
    "coral": "#F2726B",
    "amber": "#E8A44C",
}

FONT_DISPLAY = "'Fraunces', Georgia, serif"
FONT_BODY = "'Inter', -apple-system, Segoe UI, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Courier New', monospace"

CHANNELS = [
    {"name": "Direct",         "color": COLORS["gold"],    "emoji": "\U0001F7E1"},
    {"name": "Organic Search", "color": COLORS["emerald"], "emoji": "\U0001F7E2"},
    {"name": "Paid Social",    "color": COLORS["violet"],  "emoji": "\U0001F7E3"},
    {"name": "Email",          "color": COLORS["amber"],   "emoji": "\U0001F7E0"},
    {"name": "Affiliates",     "color": COLORS["coral"],   "emoji": "\U0001F534"},
    {"name": "Referral",       "color": "#6EC1E4",         "emoji": "\U0001F535"},
]

RANGE_SEED = {
    "7D":  [22, 27, 15, 9, 10, 6],
    "30D": [28, 24, 18, 11, 12, 7],
    "90D": [31, 21, 16, 14, 11, 9],
    "YTD": [26, 23, 20, 12, 13, 6],
}
RANGE_TOTAL = {"7D": 48200, "30D": 214500, "90D": 612300, "YTD": 1980400}
RANGES = ["7D", "30D", "90D", "YTD"]


# ----------------------------------------------------------------------
# Data generation (equivalent to the JS buildData() function)
# ----------------------------------------------------------------------
def jitter(base):
    return base * random.uniform(0.92, 1.08)


def build_data(range_key):
    weights = [jitter(w) for w in RANGE_SEED[range_key]]
    wsum = sum(weights)
    total = RANGE_TOTAL[range_key]
    order_total = total / random.uniform(38, 48)

    rows = []
    for c, w in zip(CHANNELS, weights):
        share = w / wsum
        revenue = total * share
        orders = max(4, round(order_total * share * random.uniform(0.9, 1.1)))
        trend = random.uniform(-8, 14)
        rows.append({
            "name": c["name"],
            "color": c["color"],
            "emoji": c["emoji"],
            "revenue": revenue,
            "orders": orders,
            "share": share * 100,
            "trend": trend,
        })
    return rows


def fmt_money(n):
    return "${:,.0f}".format(n)


def fmt_money_short(n):
    if n >= 1000:
        s = "{:.1f}".format(n / 1000).rstrip("0").rstrip(".")
        return "${}k".format(s)
    return "${:.0f}".format(n)


def hex_to_rgba(hex_color, alpha):
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
    return "rgba({},{},{},{})".format(r, g, b, alpha)


# ----------------------------------------------------------------------
# Figure builder
# ----------------------------------------------------------------------
def build_donut(data, isolated):
    names = [d["name"] for d in data]
    values = [d["revenue"] for d in data]

    if isolated is None:
        marker_colors = [d["color"] for d in data]
        pulls = [0] * len(data)
    else:
        marker_colors = [
            d["color"] if i == isolated else hex_to_rgba(d["color"], 0.22)
            for i, d in enumerate(data)
        ]
        pulls = [0.06 if i == isolated else 0 for i in range(len(data))]

    fig = go.Figure(data=[go.Pie(
        labels=names,
        values=values,
        hole=0.72,
        sort=False,
        direction="clockwise",
        textinfo="none",
        hoverinfo="label+value",
        hovertemplate="<b>%{label}</b><br>%{value:$,.0f}<extra></extra>",
        pull=pulls,
        marker=dict(colors=marker_colors, line=dict(color=COLORS["surface"], width=3)),
    )])

    total = sum(values)
    if isolated is None:
        big_text = fmt_money(total)
        cap_text = "TOTAL REVENUE"
    else:
        d = data[isolated]
        big_text = fmt_money(d["revenue"])
        cap_text = d["name"].upper()

    fig.update_layout(
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10),
        height=300,
        transition={"duration": 400, "easing": "cubic-in-out"},
        annotations=[
            dict(text=big_text, x=0.5, y=0.56, showarrow=False,
                 font=dict(family="Georgia, serif", size=26, color=COLORS["text"])),
            dict(text=cap_text, x=0.5, y=0.42, showarrow=False,
                 font=dict(family="Courier New, monospace", size=10.5, color=COLORS["muted"])),
        ],
    )
    return fig


# ----------------------------------------------------------------------
# Component builders
# ----------------------------------------------------------------------
def range_button(range_key, active):
    return html.Button(
        range_key,
        id={"type": "range-btn", "index": range_key},
        n_clicks=0,
        className="range-btn active" if active else "range-btn",
    )


def legend_row(i, d, isolated):
    row_class = "legend-row"
    if isolated == i:
        row_class += " isolated"
    elif isolated is not None:
        row_class += " dimmed"
    return html.Div(
        [
            html.Span(className="legend-dot", style={"background": d["color"]}),
            html.Span(d["name"], className="legend-name"),
            html.Span("{:.1f}%".format(d["share"]), className="legend-share"),
            html.Span(fmt_money_short(d["revenue"]), className="legend-amount"),
        ],
        id={"type": "legend-row", "index": i},
        n_clicks=0,
        className=row_class,
    )


def stat_card(label, value, delta, unit="%"):
    up = delta >= 0
    arrow = "\u25B2" if up else "\u25BC"
    cls = "d up" if up else "d down"
    return html.Div(
        [
            html.Div(label, className="k"),
            html.Div(value, className="v"),
            html.Div("{} {:.1f}{} vs prior".format(arrow, abs(delta), unit), className=cls),
        ],
        className="panel stat-card",
    )



# Column definitions used by the DataTable. Revenue/Orders/Share/Trend are
# kept as real numbers with a `type`+`format`, not pre-formatted strings —
# that's what makes sort_action="native" sort them numerically instead of
# alphabetically (a pre-formatted "$1,200" string would otherwise sort
# before "$300" because "1" < "3" as text).
TABLE_COLUMNS = [
    {"name": "Channel", "id": "channel_md", "presentation": "markdown"},
    {"name": "Revenue", "id": "revenue", "type": "numeric",
     "format": Format(scheme=Scheme.fixed, precision=0, group=Group.yes, symbol=Symbol.yes, symbol_prefix="$")},
    {"name": "Orders", "id": "orders", "type": "numeric",
     "format": Format(scheme=Scheme.fixed, precision=0, group=Group.yes)},
    {"name": "Share", "id": "share", "type": "numeric",
     "format": Format(scheme=Scheme.fixed, precision=1, symbol=Symbol.yes, symbol_suffix="%")},
    {"name": "Trend", "id": "trend", "type": "numeric",
     "format": Format(scheme=Scheme.fixed, precision=1, sign=Sign.positive, symbol=Symbol.yes, symbol_suffix="%")},
]


def build_table(data):
    records = []
    for d in data:
        records.append({
            "channel_md": "{} {}".format(d["emoji"], d["name"]),
            "revenue": d["revenue"],
            "orders": d["orders"],
            "share": d["share"],
            "trend": d["trend"],
        })
    return records


TABLE_STYLE_CONDITIONAL = [
    {"if": {"filter_query": "{trend} >= 0", "column_id": "trend"},
     "color": COLORS["emerald"]},
    {"if": {"filter_query": "{trend} < 0", "column_id": "trend"},
     "color": COLORS["coral"]},
    {"if": {"state": "active"}, "backgroundColor": COLORS["surface2"], "border": "1px solid " + COLORS["border"]},
]


# ----------------------------------------------------------------------
# App shell / index HTML (fonts + full custom CSS, matching the static build)
# ----------------------------------------------------------------------
app = Dash(__name__, title="Ledger — Revenue by Channel")
server = app.server  # exposed for WSGI deployment (gunicorn etc.)

app.index_string = """<!DOCTYPE html>
<html>
<head>
{%metas%}
<title>{%title%}</title>
{%favicon%}
{%css%}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root{
    --bg: __BG__; --surface: __SURFACE__; --surface-2: __SURFACE2__; --border: __BORDER__;
    --text: __TEXT__; --muted: __MUTED__; --gold: __GOLD__; --emerald: __EMERALD__;
    --violet: __VIOLET__; --coral: __CORAL__; --amber: __AMBER__;
  }
  *{ box-sizing:border-box; }
  html,body{ background:var(--bg); color:var(--text); font-family:'Inter',sans-serif; margin:0; min-height:100vh; }
  body{
    background-image:
      radial-gradient(circle at 15% 0%, rgba(212,167,44,0.06), transparent 45%),
      linear-gradient(var(--border) 1px, transparent 1px),
      linear-gradient(90deg, var(--border) 1px, transparent 1px);
    background-size: auto, 64px 64px, 64px 64px;
    background-attachment: fixed;
  }
  .shell{ display:grid; grid-template-columns:88px 1fr; min-height:100vh; }
  @media (max-width:860px){ .shell{ grid-template-columns:1fr; } .sidebar{ display:none; } }
  .sidebar{ border-right:1px solid var(--border); display:flex; flex-direction:column; align-items:center; padding:24px 0; gap:36px; }
  .mark{ width:40px; height:40px; border:1px solid var(--gold); border-radius:10px; display:flex; align-items:center; justify-content:center; font-family:'Fraunces',serif; font-size:19px; color:var(--gold); }
  .sidenav .item{ width:44px; height:44px; margin-bottom:6px; display:flex; align-items:center; justify-content:center; border-radius:10px; color:var(--muted); font-size:18px; }
  .sidenav .item.active{ background:var(--surface-2); color:var(--gold); box-shadow:inset 0 0 0 1px var(--border); }
  .main{ padding:32px 40px 56px; max-width:1280px; margin:0 auto; width:100%; }
  .topbar{ display:flex; align-items:flex-end; justify-content:space-between; flex-wrap:wrap; gap:16px; margin-bottom:32px; }
  .eyebrow{ font-family:'JetBrains Mono',monospace; font-size:11px; letter-spacing:.14em; text-transform:uppercase; color:var(--gold); display:block; margin-bottom:8px; }
  .topbar h1{ font-family:'Fraunces',serif; font-weight:500; font-size:32px; margin:0; }
  .topbar .sub{ color:var(--muted); font-size:14px; margin-top:6px; }
  .range-group{ display:flex; gap:4px; background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:4px; }
  .range-btn{ font-family:'JetBrains Mono',monospace; font-size:12px; background:transparent; border:none; color:var(--muted); padding:7px 14px; border-radius:7px; cursor:pointer; }
  .range-btn.active{ background:var(--gold); color:#141414; font-weight:600; }
  .panel{ background:var(--surface); border:1px solid var(--border); border-radius:16px; }
  .hero-row{ display:grid; grid-template-columns:1.1fr 1fr; gap:20px; margin-bottom:20px; }
  @media (max-width:900px){ .hero-row{ grid-template-columns:1fr; } }
  .donut-card{ padding:28px; }
  .label{ font-family:'JetBrains Mono',monospace; font-size:11px; letter-spacing:.12em; text-transform:uppercase; color:var(--muted); display:block; margin-bottom:6px; }
  .legend-card{ padding:20px 22px; display:flex; flex-direction:column; }
  .legend-row{ display:flex; align-items:center; gap:12px; padding:11px 10px; border-radius:10px; cursor:pointer; border:1px solid transparent; }
  .legend-row:hover{ background:var(--surface-2); }
  .legend-row.isolated{ background:var(--surface-2); border-color:var(--border); }
  .legend-row.dimmed{ opacity:.38; }
  .legend-dot{ width:9px; height:9px; border-radius:50%; flex:none; display:inline-block; }
  .legend-name{ font-size:13.5px; font-weight:500; flex:1; }
  .legend-share{ font-family:'JetBrains Mono',monospace; font-size:12px; color:var(--muted); width:42px; text-align:right; }
  .legend-amount{ font-family:'JetBrains Mono',monospace; font-size:13px; width:78px; text-align:right; }
  .legend-hint{ margin-top:auto; padding-top:14px; font-size:11.5px; color:var(--muted); border-top:1px dashed var(--border); }
  .stat-row{ display:grid; grid-template-columns:repeat(4,1fr); gap:16px; margin-bottom:20px; }
  @media (max-width:760px){ .stat-row{ grid-template-columns:repeat(2,1fr); } }
  .stat-card{ padding:18px 20px; }
  .stat-card .k{ font-family:'JetBrains Mono',monospace; font-size:10.5px; letter-spacing:.1em; text-transform:uppercase; color:var(--muted); }
  .stat-card .v{ font-family:'Fraunces',serif; font-size:24px; margin-top:8px; }
  .stat-card .d{ font-family:'JetBrains Mono',monospace; font-size:11.5px; margin-top:6px; }
  .d.up{ color:var(--emerald); } .d.down{ color:var(--coral); }
  .table-card{ padding:22px; }
  .footnote{ text-align:center; color:var(--muted); font-size:11.5px; font-family:'JetBrains Mono',monospace; margin-top:28px; }
</style>
</head>
<body>
{%app_entry%}
<footer>{%config%}{%scripts%}{%renderer%}</footer>
</body>
</html>"""

# Swap in the design-token values with plain string replacement rather than
# %-formatting or .format() — the Dash template above legitimately contains
# literal "{%...%}" and "%" characters (its own placeholders, and CSS
# percentages) that both of those would misinterpret as format specifiers.
for _token, _value in [
    ("__BG__", COLORS["bg"]), ("__SURFACE__", COLORS["surface"]),
    ("__SURFACE2__", COLORS["surface2"]), ("__BORDER__", COLORS["border"]),
    ("__TEXT__", COLORS["text"]), ("__MUTED__", COLORS["muted"]),
    ("__GOLD__", COLORS["gold"]), ("__EMERALD__", COLORS["emerald"]),
    ("__VIOLET__", COLORS["violet"]), ("__CORAL__", COLORS["coral"]),
    ("__AMBER__", COLORS["amber"]),
]:
    app.index_string = app.index_string.replace(_token, _value)


# ----------------------------------------------------------------------
# Layout
# ----------------------------------------------------------------------
app.layout = html.Div([
    dcc.Store(id="range-store", data="30D"),
    dcc.Store(id="data-store", data=build_data("30D")),
    dcc.Store(id="isolate-store", data=None),

    html.Div(className="shell", children=[
        html.Aside(className="sidebar", children=[
            html.Div("L", className="mark"),
            html.Nav(className="sidenav", children=[
                html.Div("\u25CE", className="item active", title="Overview"),
                html.Div("\u2637", className="item", title="Channels"),
                html.Div("\u2630", className="item", title="Reports"),
                html.Div("\u2699", className="item", title="Settings"),
            ]),
        ]),

        html.Main(className="main", children=[
            html.Div(className="topbar", children=[
                html.Div([
                    html.Span("Revenue Ledger", className="eyebrow"),
                    html.H1("Channel performance"),
                    html.Div("Where this period's revenue came from, and how it moved.", className="sub"),
                ]),
                html.Div(id="range-group", className="range-group",
                         children=[range_button(r, r == "30D") for r in RANGES]),
            ]),

            html.Div(className="hero-row", children=[
                html.Div(className="panel donut-card", children=[
                    html.Span("Revenue by channel", className="label"),
                    dcc.Graph(id="donut-graph", config={"displayModeBar": False}),
                ]),
                html.Div(className="panel legend-card", children=[
                    html.Span("Breakdown — click to isolate", className="label"),
                    html.Div(id="legend-list"),
                    html.Div("Click a row (or a chart slice) to isolate that channel. Click again to release it.",
                             className="legend-hint"),
                ]),
            ]),

            html.Div(id="stat-row", className="stat-row"),

            html.Div(className="panel table-card", children=[
                html.Span("Full breakdown", className="label"),
                dash_table.DataTable(
                    id="ledger-table",
                    columns=TABLE_COLUMNS,
                    data=[],
                    sort_action="native",
                    style_as_list_view=True,
                    style_table={"marginTop": "10px"},
                    style_header={
                        "backgroundColor": COLORS["surface"], "color": COLORS["muted"],
                        "fontFamily": "JetBrains Mono, monospace", "fontSize": "10.5px",
                        "textTransform": "uppercase", "letterSpacing": ".08em",
                        "border": "none", "borderBottom": "1px solid " + COLORS["border"],
                        "textAlign": "right",
                    },
                    style_cell={
                        "backgroundColor": COLORS["surface"], "color": COLORS["text"],
                        "fontFamily": "JetBrains Mono, monospace", "fontSize": "13px",
                        "border": "none", "borderTop": "1px solid " + COLORS["border"],
                        "textAlign": "right", "padding": "10px",
                    },
                    style_cell_conditional=[
                        {"if": {"column_id": "channel_md"}, "textAlign": "left", "fontFamily": "Inter, sans-serif"},
                    ],
                    style_data_conditional=TABLE_STYLE_CONDITIONAL,
                    markdown_options={"html": False},
                ),
            ]),

            html.Div("Demo data, regenerated on the server each time you switch ranges.", className="footnote"),
        ]),
    ]),
])


# ----------------------------------------------------------------------
# Callbacks
# ----------------------------------------------------------------------

# 1) Range button clicks -> which range is active
@app.callback(
    Output("range-store", "data"),
    Input({"type": "range-btn", "index": ALL}, "n_clicks"),
    State("range-store", "data"),
    prevent_initial_call=True,
)
def on_range_click(_n_clicks, current_range):
    triggered = ctx.triggered_id
    if triggered is None:
        return current_range
    return triggered["index"]


# 2) Range changed -> regenerate the dataset
@app.callback(
    Output("data-store", "data"),
    Input("range-store", "data"),
)
def on_range_changed(range_key):
    return build_data(range_key)


# 3) Any click that toggles isolation: a donut slice, a legend row, or a
#    range change (which always clears isolation)
@app.callback(
    Output("isolate-store", "data"),
    Input("range-store", "data"),
    Input("donut-graph", "clickData"),
    Input({"type": "legend-row", "index": ALL}, "n_clicks"),
    State("isolate-store", "data"),
    prevent_initial_call=True,
)
def on_isolate_toggle(_range_key, click_data, _legend_clicks, current_isolated):
    trigger = ctx.triggered_id

    if trigger == "range-store":
        return None

    if trigger == "donut-graph":
        if not click_data or "points" not in click_data:
            return current_isolated
        idx = click_data["points"][0]["pointNumber"]
        return None if current_isolated == idx else idx

    if isinstance(trigger, dict) and trigger.get("type") == "legend-row":
        idx = trigger["index"]
        return None if current_isolated == idx else idx

    return current_isolated


# 4) Render everything that depends on data + isolation state
@app.callback(
    Output("donut-graph", "figure"),
    Output("legend-list", "children"),
    Output("stat-row", "children"),
    Output("ledger-table", "data"),
    Output({"type": "range-btn", "index": ALL}, "className"),
    Input("data-store", "data"),
    Input("isolate-store", "data"),
    State("range-store", "data"),
)
def render(data, isolated, current_range):
    fig = build_donut(data, isolated)
    legend_children = [legend_row(i, d, isolated) for i, d in enumerate(data)]

    total_revenue = sum(d["revenue"] for d in data)
    total_orders = sum(d["orders"] for d in data)
    aov = total_revenue / total_orders if total_orders else 0
    avg_trend = sum(d["trend"] for d in data) / len(data)
    conv_rate = random.uniform(1.6, 3.4)

    stats = [
        stat_card("Total Revenue", fmt_money(total_revenue), avg_trend),
        stat_card("Orders", "{:,}".format(total_orders), avg_trend * 0.6),
        stat_card("Avg. Order Value", fmt_money(aov), avg_trend * 0.4 - 1),
        stat_card("Conversion Rate", "{:.2f}%".format(conv_rate), avg_trend * 0.3),
    ]

    records = build_table(data)

    range_classnames = [
        "range-btn active" if r == current_range else "range-btn" for r in RANGES
    ]

    return fig, legend_children, stats, records, range_classnames


if __name__ == "__main__":
    app.run(debug=True)
