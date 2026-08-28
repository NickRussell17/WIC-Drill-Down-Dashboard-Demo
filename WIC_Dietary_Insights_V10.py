# Install in bash terminal and restart (pip3 for Mac/Linux, pip for Windows)
# pip3 install dash  # Run once in your terminal, not inside this script
import pandas as pd
import plotly.express as px
import time

from dash import (
    Dash,
    dcc,
    html,
    Input,
    Output,
    State,
    ALL,
    ctx
)



# ============================================================
# 1. CREATE MOCK HIERARCHICAL DATA
# ============================================================

data = [

    # --------------------------------------------------------
    # MILK & DAIRY
    # --------------------------------------------------------

    ["13 months", "Vitamin D", "All participants",
     "Milk & dairy", "Milk", "Whole milk", 12],

    ["13 months", "Vitamin D", "All participants",
     "Milk & dairy", "Milk", "2% milk", 8],

    ["13 months", "Vitamin D", "All participants",
     "Milk & dairy", "Milk", "1% milk", 5],

    ["13 months", "Vitamin D", "All participants",
     "Milk & dairy", "Milk", "Skim milk", 2],

    ["13 months", "Vitamin D", "All participants",
     "Milk & dairy", "Yogurt", "Plain yogurt", 2],

    ["13 months", "Vitamin D", "All participants",
     "Milk & dairy", "Yogurt", "Flavored yogurt", 3],

    ["13 months", "Vitamin D", "All participants",
     "Milk & dairy", "Cheese", "Cheddar", 2],

    ["13 months", "Vitamin D", "All participants",
     "Milk & dairy", "Cheese", "Mozzarella", 2],


    # --------------------------------------------------------
    # GRAINS
    # --------------------------------------------------------

    ["13 months", "Vitamin D", "All participants",
     "Grains", "Bread products", "White bread", 5],

    ["13 months", "Vitamin D", "All participants",
     "Grains", "Bread products", "Whole wheat bread", 4],

    ["13 months", "Vitamin D", "All participants",
     "Grains", "Cereals", "Ready-to-eat cereal", 7],

    ["13 months", "Vitamin D", "All participants",
     "Grains", "Cereals", "Hot cereal", 3],

    ["13 months", "Vitamin D", "All participants",
     "Grains", "Rice & pasta", "Rice", 4],

    ["13 months", "Vitamin D", "All participants",
     "Grains", "Rice & pasta", "Pasta", 3],


    # --------------------------------------------------------
    # FRUITS
    # --------------------------------------------------------

    ["13 months", "Vitamin D", "All participants",
     "Fruits", "Whole fruit", "Banana", 5],

    ["13 months", "Vitamin D", "All participants",
     "Fruits", "Whole fruit", "Apple", 4],

    ["13 months", "Vitamin D", "All participants",
     "Fruits", "Whole fruit", "Berries", 2],

    ["13 months", "Vitamin D", "All participants",
     "Fruits", "100% juice", "Apple juice", 3],

    ["13 months", "Vitamin D", "All participants",
     "Fruits", "100% juice", "Orange juice", 2],


    # --------------------------------------------------------
    # VEGETABLES
    # --------------------------------------------------------

    ["13 months", "Vitamin D", "All participants",
     "Vegetables", "Potatoes", "Mashed potatoes", 4],

    ["13 months", "Vitamin D", "All participants",
     "Vegetables", "Potatoes", "French fries", 2],

    ["13 months", "Vitamin D", "All participants",
     "Vegetables", "Dark green vegetables", "Broccoli", 3],

    ["13 months", "Vitamin D", "All participants",
     "Vegetables", "Dark green vegetables", "Spinach", 2],

    ["13 months", "Vitamin D", "All participants",
     "Vegetables", "Red/orange vegetables", "Carrots", 3],


    # --------------------------------------------------------
    # MEAT & OTHER
    # --------------------------------------------------------

    ["13 months", "Vitamin D", "All participants",
     "Meat & other", "Poultry", "Chicken", 3],

    ["13 months", "Vitamin D", "All participants",
     "Meat & other", "Poultry", "Turkey", 1],

    ["13 months", "Vitamin D", "All participants",
     "Meat & other", "Eggs", "Whole egg", 3],

    ["13 months", "Vitamin D", "All participants",
     "Meat & other", "Beans", "Black beans", 2],

    ["13 months", "Vitamin D", "All participants",
     "Meat & other", "Beans", "Pinto beans", 2]
]


base_df = pd.DataFrame(
    data,
    columns=[
        "age_group",
        "nutrient",
        "population",
        "food_group",
        "food_subgroup",
        "food_item",
        "contribution"
    ]
)

# Keep the original mock data untouched.
# All prototype age/nutrient/population versions are built from this source.
df = base_df.copy()

# ============================================================
# 2. CREATE MOCK FILTER VARIATIONS
# ============================================================

# IMPORTANT: These are illustrative prototype values only.
# Unlike the earlier V10 mock data, the factors below change the RELATIVE
# contribution of food groups across age, nutrient, and population filters.
# This means the donut composition visibly changes when a filter is changed.
# Replace this entire section with your real analytic dataset later.

AGE_GROUP_FACTORS = {
    "13 months": {
        "Milk & dairy": 1.00, "Grains": 1.00, "Fruits": 1.00,
        "Vegetables": 1.00, "Meat & other": 1.00
    },
    "24 months": {
        "Milk & dairy": 0.84, "Grains": 1.10, "Fruits": 1.08,
        "Vegetables": 1.16, "Meat & other": 1.10
    },
    "36 months": {
        "Milk & dairy": 0.70, "Grains": 1.20, "Fruits": 1.10,
        "Vegetables": 1.28, "Meat & other": 1.22
    }
}

NUTRIENT_GROUP_FACTORS = {
    "Vitamin D": {
        "Milk & dairy": 1.65, "Grains": 1.18, "Fruits": 0.38,
        "Vegetables": 0.48, "Meat & other": 0.72
    },
    "Vitamin E": {
        "Milk & dairy": 0.68, "Grains": 1.12, "Fruits": 1.34,
        "Vegetables": 1.58, "Meat & other": 1.18
    },
    "Potassium": {
        "Milk & dairy": 1.02, "Grains": 0.72, "Fruits": 1.48,
        "Vegetables": 1.62, "Meat & other": 0.92
    },
    "Fiber": {
        "Milk & dairy": 0.16, "Grains": 1.52, "Fruits": 1.62,
        "Vegetables": 1.82, "Meat & other": 1.08
    }
}

POPULATION_GROUP_FACTORS = {
    "All participants": {
        "Milk & dairy": 1.00, "Grains": 1.00, "Fruits": 1.00,
        "Vegetables": 1.00, "Meat & other": 1.00
    },
    "Male": {
        "Milk & dairy": 0.98, "Grains": 1.04, "Fruits": 0.97,
        "Vegetables": 0.96, "Meat & other": 1.10
    },
    "Female": {
        "Milk & dairy": 1.03, "Grains": 0.98, "Fruits": 1.05,
        "Vegetables": 1.07, "Meat & other": 0.94
    }
}

mock_versions = []

for age, age_factors in AGE_GROUP_FACTORS.items():
    for nutrient, nutrient_factors in NUTRIENT_GROUP_FACTORS.items():
        for population, population_factors in POPULATION_GROUP_FACTORS.items():
            temp = base_df.copy()
            temp["age_group"] = age
            temp["nutrient"] = nutrient
            temp["population"] = population

            # Change each food group's contribution independently.
            temp["contribution"] = temp.apply(
                lambda row: row["contribution"]
                * age_factors[row["food_group"]]
                * nutrient_factors[row["food_group"]]
                * population_factors[row["food_group"]],
                axis=1
            )

            # Normalize each filter combination to a 100% contribution profile.
            total = temp["contribution"].sum()
            if total > 0:
                temp["contribution"] = temp["contribution"] / total * 100

            mock_versions.append(temp)

df = pd.concat(mock_versions, ignore_index=True)


# ============================================================
# 3. CREATE DASH APP
# ============================================================
# ============================================================
# 3. CREATE DASH APP
# ============================================================

app = Dash(__name__)
app.title = "WIC Dietary Insights • V10.2"

# ============================================================
# GLOBAL VISUAL DESIGN + CLIENTSIDE PLOTLY INTERACTIONS
# ============================================================

app.index_string = r"""
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
        <style>
            :root {
                --bg: #0A0D12;
                --surface: #12161D;
                --surface-2: #1B212B;
                --border: #2A3240;
                --text: #F1EEE6;
                --muted: #929CAA;
                --accent: #D4A72C;
                --accent-soft: rgba(212,167,44,.12);
            }

            * { box-sizing: border-box; }
            html, body { margin: 0; min-height: 100%; background: var(--bg); color: var(--text); }
            body { font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }

            .dashboard-shell { max-width: 1440px; margin: 0 auto; padding: 28px 40px 42px; }
            .topbar { margin-bottom: 28px; }
            .eyebrow {
                color: var(--accent); font-family: "JetBrains Mono", monospace;
                font-size: 11px; font-weight: 600; letter-spacing: .14em;
                text-transform: uppercase; margin-bottom: 8px;
            }
            .dashboard-title { margin: 0; font-size: clamp(34px, 4vw, 48px); line-height: 1.05; letter-spacing: -.04em; }
            .dashboard-subtitle { max-width: 820px; margin: 14px 0 0; color: #AAB2BF; font-size: 14px; line-height: 1.65; }

            .filter-panel, .panel, .kpi-card {
                background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
            }
            .filter-panel { padding: 18px; margin-bottom: 20px; }
            .filter-grid { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 16px; }
            .filter-label, .kpi-label, .panel-label {
                display: block; color: var(--muted); font-family: "JetBrains Mono", monospace;
                font-size: 10px; font-weight: 600; letter-spacing: .11em; text-transform: uppercase;
            }
            .filter-label { margin-bottom: 7px; }

            /* Dash dropdown dark styling */
            .Select-control {
                background: #0F141B !important;
                border: 1px solid var(--border) !important;
                border-radius: 9px !important;
                min-height: 38px !important;
                box-shadow: none !important;
                transition: border-color .18s ease, box-shadow .18s ease, background .18s ease;
            }
            .Select-control:hover {
                background: #121821 !important;
                border-color: #3A4352 !important;
            }
            .is-focused:not(.is-open) > .Select-control {
                border-color: var(--accent) !important;
                box-shadow: 0 0 0 2px rgba(212,167,44,.10) !important;
            }
            .is-open > .Select-control {
                background: #121821 !important;
                border-color: #3A4352 !important;
                border-bottom-left-radius: 0 !important;
                border-bottom-right-radius: 0 !important;
            }
            .Select-value, .Select-value-label {
                color: var(--text) !important;
            }
            .Select-placeholder {
                color: #7F8998 !important;
            }
            .Select-input > input {
                color: var(--text) !important;
                background: transparent !important;
            }
            .Select-arrow {
                border-top-color: #8F99A8 !important;
            }
            .is-open .Select-arrow {
                border-bottom-color: var(--accent) !important;
                border-top-color: transparent !important;
            }
            .Select-clear-zone {
                color: #8F99A8 !important;
            }
            .Select-menu-outer {
                background: #11171F !important;
                border: 1px solid #303846 !important;
                border-top: 0 !important;
                border-radius: 0 0 9px 9px !important;
                box-shadow: 0 14px 30px rgba(0,0,0,.35) !important;
                overflow: hidden !important;
                z-index: 1000 !important;
            }
            .Select-menu {
                background: #11171F !important;
            }
            .VirtualizedSelectOption,
            .Select-option {
                background: #11171F !important;
                color: #D8DDE5 !important;
                padding: 10px 12px !important;
                cursor: pointer !important;
            }
            .VirtualizedSelectFocusedOption,
            .Select-option.is-focused {
                background: #1B222D !important;
                color: #FFFFFF !important;
            }
            .VirtualizedSelectSelectedOption,
            .Select-option.is-selected {
                background: rgba(212,167,44,.14) !important;
                color: #F3D47A !important;
            }


            /* =========================================================
               DASH 4 / VERSION-AGNOSTIC DROPDOWN DARK THEME
               The older .Select-* rules above are retained for Dash 2/3.
               These selectors cover newer DCC markup as well.
               ========================================================= */
            #age-dropdown,
            #nutrient-dropdown,
            #population-dropdown {
                --Dash-Fill-Inverse-Strong: #0F141B;
                --Dash-Fill-Inverse-Weak: #11171F;
                --Dash-Fill-Strong: #1B222D;
                --Dash-Fill-Weak: #151B24;
                --Dash-Text-Primary: #F1EEE6;
                --Dash-Text-Secondary: #AAB2BF;
                --Dash-Stroke-Strong: #3A4352;
                --Dash-Stroke-Weak: #2A3240;
                color: #F1EEE6 !important;
                background-color: #0F141B !important;
                border-radius: 9px !important;
            }

            /* Closed dropdown control — supports both old and new Dash DOM */
            #age-dropdown > div,
            #nutrient-dropdown > div,
            #population-dropdown > div,
            #age-dropdown [role="combobox"],
            #nutrient-dropdown [role="combobox"],
            #population-dropdown [role="combobox"],
            #age-dropdown button,
            #nutrient-dropdown button,
            #population-dropdown button,
            #age-dropdown input,
            #nutrient-dropdown input,
            #population-dropdown input {
                background-color: #0F141B !important;
                color: #F1EEE6 !important;
                border-color: #2A3240 !important;
            }

            #age-dropdown input::placeholder,
            #nutrient-dropdown input::placeholder,
            #population-dropdown input::placeholder {
                color: #7F8998 !important;
                opacity: 1 !important;
            }

            /* Remove white fills from nested control wrappers without
               disturbing the actual option popup. */
            #age-dropdown > div > div,
            #nutrient-dropdown > div > div,
            #population-dropdown > div > div {
                background-color: #0F141B !important;
                color: #F1EEE6 !important;
            }

            /* Newer Dash menus can be rendered outside the dropdown root. */
            [role="listbox"] {
                background: #11171F !important;
                color: #D8DDE5 !important;
                border: 1px solid #303846 !important;
                box-shadow: 0 14px 30px rgba(0,0,0,.35) !important;
            }
            [role="option"] {
                background: #11171F !important;
                color: #D8DDE5 !important;
                cursor: pointer !important;
            }
            [role="option"]:hover,
            [role="option"][aria-selected="true"] {
                background: #1B222D !important;
                color: #FFFFFF !important;
            }

            /* =========================================================
               DASH 4 DROPDOWN SEARCH PANEL — DARK THEME
               The search box is mounted inside the popup, often outside
               the component root, so it must be styled globally.
               ========================================================= */
            input[placeholder="Search"],
            input[placeholder="Search..."] {
                background: #0F141B !important;
                color: #F1EEE6 !important;
                caret-color: #D4A72C !important;
                border: 1px solid #3A4352 !important;
                box-shadow: none !important;
                outline: none !important;
            }
            input[placeholder="Search"]::placeholder,
            input[placeholder="Search..."]::placeholder {
                color: #8F99A8 !important;
                opacity: 1 !important;
            }

            /* Recolor the white search strip that wraps the search input.
               :has() is supported by current Chromium/Safari/Firefox. */
            div:has(> input[placeholder="Search"]),
            div:has(> input[placeholder="Search..."]),
            div:has(input[placeholder="Search"]) > div,
            div:has(input[placeholder="Search..."]) > div {
                background-color: #11171F !important;
                color: #F1EEE6 !important;
                border-color: #303846 !important;
            }

            /* Some Dash 4 builds expose the popup through generic dialog/menu wrappers. */
            [role="listbox"] input,
            [role="listbox"] input[type="text"],
            [role="menu"] input,
            [role="menu"] input[type="text"] {
                background-color: #0F141B !important;
                color: #F1EEE6 !important;
                border-color: #3A4352 !important;
            }
            [role="listbox"] *:has(> input),
            [role="menu"] *:has(> input) {
                background-color: #11171F !important;
                color: #F1EEE6 !important;
            }

            .kpi-grid { display: grid; grid-template-columns: repeat(4,minmax(0,1fr)); gap: 14px; margin-bottom: 20px; }
            .kpi-card {
                padding: 19px; min-height: 106px;
                transition: transform .18s cubic-bezier(.2,.8,.2,1),
                            border-color .18s ease,
                            box-shadow .18s ease,
                            background .18s ease;
                will-change: transform;
            }
            .kpi-card:hover {
                transform: translateY(-3px);
                border-color: #3A4352;
                background: #151A22;
                box-shadow: 0 10px 26px rgba(0,0,0,.18);
            }
            .kpi-label { margin-bottom: 11px; }
            .kpi-value { margin: 0; font-size: 21px; line-height: 1.25; }

            .hero-grid { display: grid; grid-template-columns: minmax(0,1.55fr) minmax(330px,.55fr); gap: 20px; align-items: stretch; }
            .panel { overflow: hidden; }
            .chart-panel { padding: 22px 20px 8px; min-width: 0; }
            .side-panel { padding: 22px; min-height: 680px; display: flex; flex-direction: column; }
            .panel-label { margin-bottom: 13px; }

            /* ---------- BREAKDOWN LIST ---------- */
            .breakdown-head { display:flex; align-items:flex-end; justify-content:space-between; gap:10px; margin-bottom: 10px; }
            .breakdown-head .panel-label { margin: 0; }
            .isolate-hint { color: var(--muted); font-size: 11px; white-space: nowrap; }
            .breakdown-list { display:flex; flex-direction:column; gap:5px; margin-bottom: 18px; }
            .breakdown-row {
                position:relative; width:100%; border:1px solid transparent; background:transparent;
                color:var(--text); border-radius:10px; padding:10px 10px; cursor:pointer;
                text-align:left; overflow:hidden; transition: transform .14s ease, background .14s ease,
                border-color .14s ease, opacity .14s ease;
            }
            .breakdown-row::before {
                content:""; position:absolute; inset:0 auto 0 0; width:var(--bar-width,0%);
                background:rgba(212,167,44,.075); pointer-events:none; transition:width .25s ease;
            }
            .breakdown-row:hover {
                transform: translateX(4px); background:var(--surface-2); border-color:var(--border);
            }
            .breakdown-row.isolated { background:var(--accent-soft); border-color:rgba(212,167,44,.42); }
            .breakdown-row.dimmed { opacity:.42; }
            .breakdown-main, .breakdown-sub { position:relative; z-index:1; display:flex; align-items:center; }
            .breakdown-main { gap:10px; }
            .breakdown-sub { justify-content:space-between; padding-left:19px; margin-top:4px; color:var(--muted); font-size:11px; }
            .legend-dot { width:9px; height:9px; border-radius:50%; flex:none; }
            .breakdown-name { flex:1; font-size:13px; font-weight:500; min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
            .breakdown-share { font-family:"JetBrains Mono",monospace; font-size:11px; color:#B9C0CB; }
            .breakdown-value { font-family:"JetBrains Mono",monospace; }

            .side-divider { border:0; border-top:1px dashed var(--border); width:100%; margin: 6px 0 18px; }
            .breadcrumb { color:#DFDCD3; font-size:13px; line-height:1.55; margin-bottom:14px; }
            .back-button {
                width:fit-content; padding:8px 13px; border:1px solid var(--border); border-radius:8px;
                background:var(--surface-2); color:var(--text); font-weight:600; cursor:pointer;
                transition:transform .14s ease,border-color .14s ease,color .14s ease; margin-bottom:18px;
            }
            .back-button:hover:not(:disabled) { transform:translateY(-1px); border-color:var(--accent); color:var(--accent); }
            .back-button:disabled { opacity:.35; cursor:default; }
            .instruction-box {
                margin-top:auto; padding:14px; background:var(--accent-soft);
                border:1px solid rgba(212,167,44,.28); border-radius:11px;
                color:#DDD8CC; line-height:1.55; font-size:12px;
            }
            .interaction-hint { margin-top:14px; padding-top:14px; border-top:1px dashed var(--border); color:var(--muted); font-size:11px; line-height:1.55; }

            /* Plotly SVG slices are genuinely clickable. Force hand cursor. */
            #donut-chart .js-plotly-plot,
            #donut-chart .plot-container,
            #donut-chart .svg-container { cursor: default; }
            #donut-chart .slice,
            #donut-chart .slice path,
            #donut-chart g.slice,
            #donut-chart g.slice path {
                cursor: pointer !important;
            }

            /*
               Smooth donut hover: use a tiny SVG scale rather than Plotly pull.
               This mirrors the KPI-card motion and avoids a full pie redraw.
            */
            #donut-chart g.slice {
                transform-box: fill-box;
                transform-origin: center;
                transition: transform .18s cubic-bezier(.2,.8,.2,1),
                            filter .18s ease,
                            opacity .18s ease;
                will-change: transform;
            }
            #donut-chart g.slice:hover {
                transform: scale(1.012);
                filter: brightness(1.035) drop-shadow(0 3px 7px rgba(0,0,0,.14));
            }
            #donut-chart g.slice:active {
                transform: scale(1.016);
                transition-duration: .10s;
            }

            /* =========================================================
               V10.2 CLICK ANIMATION — SMOOTH MODERN SELECTION
               The animation is driven by JavaScript's Web Animations API
               on the actual SVG slice group, which is more reliable than
               a class-only keyframe on Plotly's transformed SVG groups.
               ========================================================= */
            #donut-chart g.slice {
                transform-box: fill-box;
                transform-origin: center;
                will-change: transform, opacity, filter;
            }

            #donut-chart g.slice.wic-faded {
                opacity: .24 !important;
                filter: saturate(.72) brightness(.82);
            }

            #donut-chart g.slice.wic-selected {
                opacity: 1 !important;
                filter: brightness(1.10) drop-shadow(0 4px 9px rgba(0,0,0,.20));
            }

            @media (prefers-reduced-motion: reduce) {
                #donut-chart g.slice.wic-faded { opacity: .55 !important; }
            }

            @media (max-width: 980px) {
                .hero-grid { grid-template-columns:1fr; }
                .kpi-grid { grid-template-columns:repeat(2,minmax(0,1fr)); }
                .side-panel { min-height:auto; }
            }
            @media (max-width: 700px) {
                .dashboard-shell { padding:18px; }
                .filter-grid,.kpi-grid { grid-template-columns:1fr; }
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>

        <script>
        /*
           Version-agnostic dark styling for Dash dropdowns.
           Dash has changed Dropdown's internal React markup across releases,
           so this applies the final colors directly after render and when
           menus are mounted dynamically.
        */
        (function () {
            const ids = ['age-dropdown','nutrient-dropdown','population-dropdown'];
            const dark = '#0F141B';
            const menu = '#11171F';
            const text = '#F1EEE6';
            const border = '#2A3240';

            function setImportant(el, prop, value) {
                if (el && el.style) el.style.setProperty(prop, value, 'important');
            }

            function styleDropdownRoot(root) {
                if (!root) return;
                setImportant(root, 'background-color', dark);
                setImportant(root, 'color', text);
                root.style.setProperty('--Dash-Fill-Inverse-Strong', dark);
                root.style.setProperty('--Dash-Fill-Inverse-Weak', menu);
                root.style.setProperty('--Dash-Text-Primary', text);
                root.style.setProperty('--Dash-Stroke-Weak', border);

                const nodes = root.querySelectorAll('div, button, input, [role="combobox"]');
                nodes.forEach(function(el) {
                    const role = el.getAttribute('role');
                    const cls = String(el.className || '');
                    const tag = el.tagName;
                    const computed = window.getComputedStyle(el);

                    /* Only recolor interactive/control wrappers, not arbitrary text spans. */
                    if (role === 'combobox' || tag === 'INPUT' || tag === 'BUTTON' ||
                        cls.includes('control') || cls.includes('Control') ||
                        cls.includes('Select') ||
                        computed.backgroundColor === 'rgb(255, 255, 255)') {
                        setImportant(el, 'background-color', dark);
                        setImportant(el, 'color', text);
                        setImportant(el, 'border-color', border);
                    }
                });
            }

            function styleMenus() {
                document.querySelectorAll('[role="listbox"]').forEach(function(el) {
                    setImportant(el, 'background-color', menu);
                    setImportant(el, 'color', text);
                    setImportant(el, 'border-color', '#303846');
                });
                document.querySelectorAll('[role="option"]').forEach(function(el) {
                    setImportant(el, 'background-color', menu);
                    setImportant(el, 'color', '#D8DDE5');
                    setImportant(el, 'cursor', 'pointer');
                });

                /* Dash 4 renders a separate search header above the options.
                   It may be portaled outside the Dropdown root, so find it globally
                   and recolor the input plus only its nearby popup wrappers. */
                document.querySelectorAll('input[placeholder="Search"], input[placeholder="Search..."]').forEach(function(inp) {
                    setImportant(inp, 'background-color', dark);
                    setImportant(inp, 'color', text);
                    setImportant(inp, 'caret-color', '#D4A72C');
                    setImportant(inp, 'border-color', '#3A4352');
                    setImportant(inp, 'box-shadow', 'none');

                    let node = inp.parentElement;
                    let depth = 0;
                    while (node && depth < 3 && node !== document.body) {
                        setImportant(node, 'background-color', menu);
                        setImportant(node, 'color', text);
                        setImportant(node, 'border-color', '#303846');
                        node = node.parentElement;
                        depth += 1;
                    }
                });
            }

            function applyDropdownTheme() {
                ids.forEach(function(id) { styleDropdownRoot(document.getElementById(id)); });
                styleMenus();
            }

            const obs = new MutationObserver(applyDropdownTheme);
            obs.observe(document.documentElement, {childList:true, subtree:true});
            window.addEventListener('load', applyDropdownTheme);
            document.addEventListener('click', function(){ setTimeout(applyDropdownTheme, 0); });
            setInterval(applyDropdownTheme, 800);
        })();
        </script>

        <script>
        /*
           Native Plotly event hook. No jQuery is required.
           It binds directly to the rendered Plotly graph and changes each pie
           slice hover styling directly in the browser, so hover responds immediately without redrawing the pie.
        */
        (function () {
            function currentBasePull(gd) {
                var labels = (gd.data && gd.data[0] && gd.data[0].labels) || [];
                var isolated = gd.layout && gd.layout.meta ? gd.layout.meta.isolated_label : null;
                return labels.map(function(label) { return label === isolated ? 0.045 : 0.002; });
            }

            function bindDonut() {
                var gd = document.querySelector('#donut-chart .js-plotly-plot');
                if (!gd || gd.__wicHoverBound || typeof gd.on !== 'function' || typeof Plotly === 'undefined') return;
                gd.__wicHoverBound = true;

                /*
                   Hover motion is intentionally CSS-only. Plotly `pull` redraws the
                   whole pie and feels jerky, so it is reserved for persistent
                   sidebar isolation only.
                */
                gd.on('plotly_hover', function() {
                    gd.style.cursor = 'pointer';
                });

                gd.on('plotly_unhover', function() {
                    gd.style.cursor = 'default';
                });

                gd.on('plotly_click', function(ev) {
                    /*
                       Smooth Ledger-style selection cue.
                       1) sibling slices fade immediately,
                       2) selected slice performs a restrained spring pulse,
                       3) Dash then replaces the donut with the next hierarchy level.
                    */
                    var slices = Array.from(gd.querySelectorAll('g.slice'));
                    if (!slices.length || !ev || !ev.points || !ev.points.length) return;

                    var pointNumber = ev.points[0].pointNumber;
                    var selected = slices[pointNumber];
                    if (!selected) return;

                    if (gd.__wicClickTimer) clearTimeout(gd.__wicClickTimer);

                    slices.forEach(function(slice, idx) {
                        slice.classList.remove('wic-faded', 'wic-selected');
                        if (idx === pointNumber) {
                            slice.classList.add('wic-selected');
                        } else {
                            slice.classList.add('wic-faded');
                        }
                    });

                    /* Web Animations API reliably animates Plotly's SVG groups. */
                    if (selected.getAnimations) {
                        selected.getAnimations().forEach(function(anim) { anim.cancel(); });
                    }

                    if (selected.animate && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
                        selected.animate(
                            [
                                { transform: 'scale(1)', offset: 0 },
                                { transform: 'scale(1.028)', offset: 0.36 },
                                { transform: 'scale(0.996)', offset: 0.62 },
                                { transform: 'scale(1.012)', offset: 0.82 },
                                { transform: 'scale(1)', offset: 1 }
                            ],
                            {
                                duration: 420,
                                easing: 'cubic-bezier(.22,.8,.24,1)',
                                fill: 'both'
                            }
                        );
                    }

                    gd.__wicClickTimer = setTimeout(function() {
                        slices.forEach(function(slice) {
                            slice.classList.remove('wic-faded', 'wic-selected');
                        });
                    }, 440);
                });

                gd.addEventListener('mousemove', function(e) {
                    var slice = e.target && e.target.closest ? e.target.closest('.slice') : null;
                    gd.style.cursor = slice ? 'pointer' : 'default';
                });
            }

            var observer = new MutationObserver(function() { bindDonut(); });
            observer.observe(document.documentElement, {childList:true, subtree:true});
            window.addEventListener('load', bindDonut);
            setInterval(bindDonut, 600);
        })();
        </script>
    </body>
</html>
"""

# ============================================================
# 4. APP LAYOUT
# ============================================================

app.layout = html.Div(
    className="dashboard-shell",
    children=[
        html.Div(
            className="topbar",
            children=[
                html.Div("Interactive nutrition analytics", className="eyebrow"),
                html.H1("WIC Dietary Insights", className="dashboard-title"),
                html.P(
                    "Explore how foods and food groups contribute to nutrient intake across age groups and populations. "
                    "Click the donut to drill down; use the breakdown list to isolate a slice.",
                    className="dashboard-subtitle"
                )
            ]
        ),

        html.Div(
            className="filter-panel",
            children=[html.Div(
                className="filter-grid",
                children=[
                    html.Div([
                        html.Label("Age group", className="filter-label"),
                        dcc.Dropdown(
                            id="age-dropdown", className="wic-dark-dropdown",
                            options=[{"label":x,"value":x} for x in sorted(df["age_group"].unique())],
                            value="13 months", clearable=False
                        )
                    ]),
                    html.Div([
                        html.Label("Nutrient", className="filter-label"),
                        dcc.Dropdown(
                            id="nutrient-dropdown", className="wic-dark-dropdown",
                            options=[{"label":x,"value":x} for x in sorted(df["nutrient"].unique())],
                            value="Vitamin D", clearable=False
                        )
                    ]),
                    html.Div([
                        html.Label("Population", className="filter-label"),
                        dcc.Dropdown(
                            id="population-dropdown", className="wic-dark-dropdown",
                            options=[{"label":x,"value":x} for x in sorted(df["population"].unique())],
                            value="All participants", clearable=False
                        )
                    ])
                ]
            )]
        ),

        dcc.Store(id="drill-state", data={"level":1,"food_group":None,"food_subgroup":None}),
        dcc.Store(id="isolate-state", data={"label":None}),

        html.Div(
            className="kpi-grid",
            children=[
                html.Div(className="kpi-card", children=[html.Div("Current level",className="kpi-label"), html.H3(id="level-card",children="Food group",className="kpi-value")]),
                html.Div(className="kpi-card", children=[html.Div("Selected group",className="kpi-label"), html.H3(id="group-card",children="None",className="kpi-value")]),
                html.Div(className="kpi-card", children=[html.Div("Selected subgroup",className="kpi-label"), html.H3(id="subgroup-card",children="None",className="kpi-value")]),
                html.Div(className="kpi-card", children=[html.Div("Current contribution",className="kpi-label"), html.H3(id="contribution-card",children="100%",className="kpi-value")])
            ]
        ),

        html.Div(
            className="hero-grid",
            children=[
                html.Div(
                    className="panel chart-panel",
                    children=[
                        html.Div("Food contribution explorer", className="panel-label"),
                        dcc.Graph(
                            id="donut-chart",
                            config={"displayModeBar":False,"displaylogo":False,"responsive":True},
                            style={"height":"650px"},
                            clear_on_unhover=True
                        )
                    ]
                ),
                html.Div(
                    className="panel side-panel",
                    children=[
                        html.Div(
                            className="breakdown-head",
                            children=[
                                html.Div(id="breakdown-title", children="Current breakdown", className="panel-label"),
                                html.Div("Click to isolate a slice", className="isolate-hint")
                            ]
                        ),
                        html.Div(id="breakdown-list", className="breakdown-list"),
                        html.Hr(className="side-divider"),
                        html.Div("Drill-down path", className="panel-label"),
                        html.Div(id="breadcrumb",children="Food groups",className="breadcrumb"),
                        html.Button("← Back",id="back-button",n_clicks=0,disabled=True,className="back-button"),
                        html.Div(id="instruction-box",className="instruction-box",children="Click a food group to begin drilling down."),
                        html.Div("Chart: hover to lift a slice, click to drill down. Breakdown list: click a row to isolate/un-isolate that slice.", className="interaction-hint")
                    ]
                )
            ]
        )
    ]
)

# ============================================================
# 5. HELPERS
# ============================================================

def filter_data(age, nutrient, population):
    return df[
        (df["age_group"] == age)
        & (df["nutrient"] == nutrient)
        & (df["population"] == population)
    ].copy()


def make_breakdown(chart_data, label_col, isolated_label=None):
    """Build the clickable Ledger-style breakdown list."""
    if chart_data.empty:
        return [html.Div("No data", style={"color":"#929CAA"})]

    ordered = chart_data.sort_values("contribution", ascending=False).reset_index(drop=True)
    total = ordered["contribution"].sum()
    colors = px.colors.qualitative.Plotly
    rows = []

    for i, row in ordered.iterrows():
        label = str(row[label_col])
        value = float(row["contribution"])
        share = (value / total * 100) if total else 0
        classes = ["breakdown-row"]
        if isolated_label:
            classes.append("isolated" if label == isolated_label else "dimmed")

        rows.append(
            html.Button(
                id={"type":"breakdown-row","index":label},
                n_clicks=0,
                className=" ".join(classes),
                style={"--bar-width":f"{share:.1f}%"},
                title=f"Click to {'clear isolation' if label == isolated_label else 'isolate'} {label}",
                children=[
                    html.Div(className="breakdown-main", children=[
                        html.Span(className="legend-dot", style={"backgroundColor":colors[i % len(colors)]}),
                        html.Span(label,className="breakdown-name"),
                        html.Span(f"{share:.1f}%",className="breakdown-share")
                    ]),
                    html.Div(className="breakdown-sub", children=[
                        html.Span("Contribution"),
                        html.Span(f"{value:.1f}",className="breakdown-value")
                    ])
                ]
            )
        )
    return rows


def make_figure(
    chart_data,
    label_col,
    title,
    hover_share_text,
    isolated_label=None,
    center_label="Total contribution",
    center_value="100%"
):
    """Create a stable Ledger-inspired Plotly donut for V10."""
    ordered = chart_data.sort_values("contribution", ascending=False).reset_index(drop=True)
    labels = ordered[label_col].astype(str).tolist()
    pulls = [0.025 if label == isolated_label else 0 for label in labels]

    fig = px.pie(
        ordered,
        names=label_col,
        values="contribution",
        hole=0.70,
        custom_data=[label_col]
    )

    fig.update_traces(
        textposition="inside",
        textinfo="label+percent",
        pull=pulls,
        marker=dict(line=dict(color="#12161D", width=2)),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Contribution: %{value:.1f}<br>"
            + hover_share_text + ": %{percent}<extra></extra>"
        ),
        hoverlabel=dict(
            bgcolor="#1B212B",
            bordercolor="#364050",
            font=dict(color="#F1EEE6", size=13)
        ),
        sort=False
    )

    display_label = str(center_label or "")
    if len(display_label) > 22:
        words = display_label.split()
        midpoint = max(1, len(words) // 2)
        display_label = " ".join(words[:midpoint]) + "<br>" + " ".join(words[midpoint:])

    fig.update_layout(
        paper_bgcolor="#12161D",
        plot_bgcolor="#12161D",
        font=dict(color="#ECE9E1", family="Inter, Arial, sans-serif"),
        title=dict(text=title, x=.02, xanchor="left", font=dict(size=18, color="#ECE9E1")),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#AAB1BD", size=11)),
        annotations=[
            dict(
                x=.5, y=.535, text=f"<b>{center_value}</b>", showarrow=False,
                xanchor="center", yanchor="middle",
                font=dict(family="Georgia, serif", size=30, color="#F1EEE6")
            ),
            dict(
                x=.5, y=.445, text=display_label.upper(), showarrow=False,
                xanchor="center", yanchor="middle", align="center",
                font=dict(family="JetBrains Mono, monospace", size=10.5, color="#929CAA")
            )
        ],
        margin=dict(t=72, b=30, l=18, r=18),
        # Do not use Plotly's pie transition here. Changing hierarchy labels during
        # a pie morph can leave stale clickData. CSS above supplies the animation.
        hovermode="closest",
        meta={"isolated_label": isolated_label}
    )
    return fig


# ============================================================
# 6. SIDEBAR ISOLATION CALLBACK
# ============================================================

@app.callback(
    Output("isolate-state","data"),
    Input({"type":"breakdown-row","index":ALL},"n_clicks"),
    State("isolate-state","data"),
    prevent_initial_call=True
)
def update_isolation(_clicks, isolate_state):
    triggered = ctx.triggered_id
    if not isinstance(triggered, dict) or triggered.get("type") != "breakdown-row":
        return isolate_state
    label = triggered.get("index")
    current = (isolate_state or {}).get("label")
    return {"label": None if current == label else label}


# ============================================================
# 7. MAIN DASHBOARD CALLBACK
# ============================================================

@app.callback(
    Output("donut-chart","figure"),
    Output("drill-state","data"),
    Output("back-button","disabled"),
    Output("breadcrumb","children"),
    Output("level-card","children"),
    Output("group-card","children"),
    Output("subgroup-card","children"),
    Output("contribution-card","children"),
    Output("instruction-box","children"),
    Output("breakdown-title","children"),
    Output("breakdown-list","children"),
    Input("donut-chart","clickData"),
    Input("back-button","n_clicks"),
    Input("age-dropdown","value"),
    Input("nutrient-dropdown","value"),
    Input("population-dropdown","value"),
    Input("isolate-state","data"),
    State("drill-state","data")
)
def update_dashboard(click_data, back_clicks, age, nutrient, population, isolate_state, drill_state):
    filtered = filter_data(age, nutrient, population)
    triggered_id = ctx.triggered_id
    isolated_label = (isolate_state or {}).get("label")
    drill_state = drill_state or {"level":1, "food_group":None, "food_subgroup":None}

    # Filters always return to the top of the hierarchy.
    if triggered_id in ["age-dropdown", "nutrient-dropdown", "population-dropdown"]:
        drill_state = {"level":1, "food_group":None, "food_subgroup":None}

    # Back navigation.
    elif triggered_id == "back-button":
        if drill_state.get("level") == 3:
            drill_state = {
                "level":2,
                "food_group":drill_state.get("food_group"),
                "food_subgroup":None
            }
        elif drill_state.get("level") == 2:
            drill_state = {"level":1, "food_group":None, "food_subgroup":None}

    # Drill-down. Validate the clicked label against the CURRENT level before
    # accepting it. This prevents stale Plotly clickData from creating empty levels.
    elif triggered_id == "donut-chart" and click_data:
        # Give the browser enough time to complete the smooth selection pulse
        # and sibling fade before the current donut is replaced by drill-down.
        time.sleep(0.42)
        point = click_data.get("points", [{}])[0]
        clicked_label = point.get("label")
        level = drill_state.get("level", 1)

        if level == 1:
            valid = set(filtered["food_group"].astype(str).unique())
            if clicked_label in valid:
                drill_state = {"level":2, "food_group":clicked_label, "food_subgroup":None}

        elif level == 2:
            selected_group = drill_state.get("food_group")
            level2 = filtered[filtered["food_group"] == selected_group]
            valid = set(level2["food_subgroup"].astype(str).unique())
            if clicked_label in valid:
                drill_state = {
                    "level":3,
                    "food_group":selected_group,
                    "food_subgroup":clicked_label
                }

    # ---------------- LEVEL 1: FOOD GROUPS ----------------
    if drill_state.get("level") == 1:
        chart_data = filtered.groupby("food_group", as_index=False)["contribution"].sum()
        valid_labels = set(chart_data["food_group"].astype(str))
        active_isolate = isolated_label if isolated_label in valid_labels else None
        total = chart_data["contribution"].sum()

        fig = make_figure(
            chart_data,
            "food_group",
            f"{nutrient} contribution by food group",
            "Share",
            active_isolate,
            center_label="Total contribution",
            center_value="100%"
        )

        return (
            fig, drill_state, True, "Food groups", "Food group", "None", "None", f"{total:.1f}",
            "Level 1: Click a food group in the donut to view its food subgroups.",
            "Food-group breakdown", make_breakdown(chart_data, "food_group", active_isolate)
        )

    # ---------------- LEVEL 2: FOOD SUBGROUPS ----------------
    if drill_state.get("level") == 2:
        selected_group = drill_state.get("food_group")
        subgroup_data = filtered[filtered["food_group"] == selected_group]

        # Safety fallback: never render an empty level.
        if subgroup_data.empty:
            drill_state = {"level":1, "food_group":None, "food_subgroup":None}
            chart_data = filtered.groupby("food_group", as_index=False)["contribution"].sum()
            total = chart_data["contribution"].sum()
            fig = make_figure(chart_data, "food_group", f"{nutrient} contribution by food group", "Share")
            return (
                fig, drill_state, True, "Food groups", "Food group", "None", "None", f"{total:.1f}",
                "Click a food group to begin drilling down.",
                "Food-group breakdown", make_breakdown(chart_data, "food_group")
            )

        chart_data = subgroup_data.groupby("food_subgroup", as_index=False)["contribution"].sum()
        valid_labels = set(chart_data["food_subgroup"].astype(str))
        active_isolate = isolated_label if isolated_label in valid_labels else None
        total = chart_data["contribution"].sum()
        parent_total = filtered["contribution"].sum()
        selected_share = (total / parent_total * 100) if parent_total else 0

        fig = make_figure(
            chart_data,
            "food_subgroup",
            f"{selected_group}: Food subgroups",
            "Share within group",
            active_isolate,
            center_label=selected_group,
            center_value=f"{selected_share:.1f}%"
        )

        breadcrumb = f"Food groups  >  {selected_group}"
        return (
            fig, drill_state, False, breadcrumb, "Food subgroup", selected_group, "None", f"{total:.1f}",
            "Level 2: Click a subgroup in the donut to view individual foods.",
            f"{selected_group} breakdown", make_breakdown(chart_data, "food_subgroup", active_isolate)
        )

    # ---------------- LEVEL 3: INDIVIDUAL FOODS ----------------
    selected_group = drill_state.get("food_group")
    selected_subgroup = drill_state.get("food_subgroup")
    food_data = filtered[
        (filtered["food_group"] == selected_group)
        & (filtered["food_subgroup"] == selected_subgroup)
    ]

    # Safety fallback to Level 2 if a stale/invalid subgroup ever gets through.
    if food_data.empty:
        subgroup_data = filtered[filtered["food_group"] == selected_group]
        if not subgroup_data.empty:
            drill_state = {"level":2, "food_group":selected_group, "food_subgroup":None}
            chart_data = subgroup_data.groupby("food_subgroup", as_index=False)["contribution"].sum()
            total = chart_data["contribution"].sum()
            parent_total = filtered["contribution"].sum()
            selected_share = (total / parent_total * 100) if parent_total else 0
            fig = make_figure(
                chart_data, "food_subgroup", f"{selected_group}: Food subgroups", "Share within group",
                center_label=selected_group, center_value=f"{selected_share:.1f}%"
            )
            return (
                fig, drill_state, False, f"Food groups  >  {selected_group}",
                "Food subgroup", selected_group, "None", f"{total:.1f}",
                "Click a subgroup in the donut to view individual foods.",
                f"{selected_group} breakdown", make_breakdown(chart_data, "food_subgroup")
            )

    chart_data = food_data.groupby("food_item", as_index=False)["contribution"].sum()
    valid_labels = set(chart_data["food_item"].astype(str))
    active_isolate = isolated_label if isolated_label in valid_labels else None
    total = chart_data["contribution"].sum()
    group_total = filtered[filtered["food_group"] == selected_group]["contribution"].sum()
    subgroup_share = (total / group_total * 100) if group_total else 0

    fig = make_figure(
        chart_data,
        "food_item",
        f"{selected_subgroup}: Individual foods",
        "Share within subgroup",
        active_isolate,
        center_label=selected_subgroup,
        center_value=f"{subgroup_share:.1f}%"
    )

    breadcrumb = f"Food groups  >  {selected_group}  >  {selected_subgroup}"
    return (
        fig, drill_state, False, breadcrumb, "Individual food", selected_group, selected_subgroup, f"{total:.1f}",
        f"Level 3: You are viewing individual foods within {selected_subgroup}. Use Back to return.",
        f"{selected_subgroup} breakdown", make_breakdown(chart_data, "food_item", active_isolate)
    )


# ============================================================
# 8. RUN THE APP
# ============================================================

if __name__ == "__main__":
    app.run(debug=True)
