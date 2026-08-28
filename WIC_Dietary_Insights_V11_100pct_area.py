# WIC Dietary Insights — Version 12
# Datawrapper-inspired 100% stacked area plot with reliable 3-level drill-down
# Install once if needed: python3 -m pip install dash pandas plotly

import math
import pandas as pd
import plotly.graph_objects as go

from dash import Dash, dcc, html, Input, Output, State, ALL, ctx

# ============================================================
# 1. BASE HIERARCHICAL MOCK DATA
# ============================================================
# Illustrative prototype values only. Replace with real estimates later.

data = [
    ["13 months", "Vitamin D", "All participants", "Milk & dairy", "Milk", "Whole milk", 12],
    ["13 months", "Vitamin D", "All participants", "Milk & dairy", "Milk", "2% milk", 8],
    ["13 months", "Vitamin D", "All participants", "Milk & dairy", "Milk", "1% milk", 5],
    ["13 months", "Vitamin D", "All participants", "Milk & dairy", "Milk", "Skim milk", 2],
    ["13 months", "Vitamin D", "All participants", "Milk & dairy", "Yogurt", "Plain yogurt", 2],
    ["13 months", "Vitamin D", "All participants", "Milk & dairy", "Yogurt", "Flavored yogurt", 3],
    ["13 months", "Vitamin D", "All participants", "Milk & dairy", "Cheese", "Cheddar", 2],
    ["13 months", "Vitamin D", "All participants", "Milk & dairy", "Cheese", "Mozzarella", 2],

    ["13 months", "Vitamin D", "All participants", "Grains", "Bread products", "White bread", 5],
    ["13 months", "Vitamin D", "All participants", "Grains", "Bread products", "Whole wheat bread", 4],
    ["13 months", "Vitamin D", "All participants", "Grains", "Cereals", "Ready-to-eat cereal", 7],
    ["13 months", "Vitamin D", "All participants", "Grains", "Cereals", "Hot cereal", 3],
    ["13 months", "Vitamin D", "All participants", "Grains", "Rice & pasta", "Rice", 4],
    ["13 months", "Vitamin D", "All participants", "Grains", "Rice & pasta", "Pasta", 3],

    ["13 months", "Vitamin D", "All participants", "Fruits", "Whole fruit", "Banana", 5],
    ["13 months", "Vitamin D", "All participants", "Fruits", "Whole fruit", "Apple", 4],
    ["13 months", "Vitamin D", "All participants", "Fruits", "Whole fruit", "Berries", 2],
    ["13 months", "Vitamin D", "All participants", "Fruits", "100% juice", "Apple juice", 3],
    ["13 months", "Vitamin D", "All participants", "Fruits", "100% juice", "Orange juice", 2],

    ["13 months", "Vitamin D", "All participants", "Vegetables", "Potatoes", "Mashed potatoes", 4],
    ["13 months", "Vitamin D", "All participants", "Vegetables", "Potatoes", "French fries", 2],
    ["13 months", "Vitamin D", "All participants", "Vegetables", "Dark green vegetables", "Broccoli", 3],
    ["13 months", "Vitamin D", "All participants", "Vegetables", "Dark green vegetables", "Spinach", 2],
    ["13 months", "Vitamin D", "All participants", "Vegetables", "Red/orange vegetables", "Carrots", 3],

    ["13 months", "Vitamin D", "All participants", "Meat & other", "Poultry", "Chicken", 3],
    ["13 months", "Vitamin D", "All participants", "Meat & other", "Poultry", "Turkey", 1],
    ["13 months", "Vitamin D", "All participants", "Meat & other", "Eggs", "Whole egg", 3],
    ["13 months", "Vitamin D", "All participants", "Meat & other", "Beans", "Black beans", 2],
    ["13 months", "Vitamin D", "All participants", "Meat & other", "Beans", "Pinto beans", 2],
]

base_df = pd.DataFrame(
    data,
    columns=[
        "age_group", "nutrient", "population",
        "food_group", "food_subgroup", "food_item", "contribution"
    ]
)

# ============================================================
# 2. MOCK ANCHOR VALUES AT 13 / 24 / 36 MONTHS
# ============================================================

ANCHOR_AGES = [13, 24, 36]
AGE_LABEL = {13: "13 months", 24: "24 months", 36: "36 months"}

GROUP_AGE_FACTORS = {
    13: {"Milk & dairy":1.00,"Grains":1.00,"Fruits":1.00,"Vegetables":1.00,"Meat & other":1.00},
    24: {"Milk & dairy":0.79,"Grains":1.13,"Fruits":1.10,"Vegetables":1.22,"Meat & other":1.15},
    36: {"Milk & dairy":0.61,"Grains":1.29,"Fruits":1.17,"Vegetables":1.38,"Meat & other":1.32},
}

NUTRIENT_GROUP_FACTORS = {
    "Vitamin D": {"Milk & dairy":1.72,"Grains":1.18,"Fruits":0.36,"Vegetables":0.46,"Meat & other":0.70},
    "Vitamin E": {"Milk & dairy":0.62,"Grains":1.08,"Fruits":1.38,"Vegetables":1.66,"Meat & other":1.18},
    "Potassium": {"Milk & dairy":1.02,"Grains":0.68,"Fruits":1.56,"Vegetables":1.72,"Meat & other":0.91},
    "Fiber": {"Milk & dairy":0.14,"Grains":1.62,"Fruits":1.70,"Vegetables":1.92,"Meat & other":1.11},
}

POPULATION_GROUP_FACTORS = {
    "All participants": {"Milk & dairy":1.00,"Grains":1.00,"Fruits":1.00,"Vegetables":1.00,"Meat & other":1.00},
    "Male": {"Milk & dairy":0.96,"Grains":1.07,"Fruits":0.95,"Vegetables":0.93,"Meat & other":1.14},
    "Female": {"Milk & dairy":1.05,"Grains":0.96,"Fruits":1.08,"Vegetables":1.11,"Meat & other":0.90},
}

SUBGROUP_AGE_FACTORS = {
    13: {},
    24: {
        "Milk":0.86,"Yogurt":1.18,"Cheese":1.12,
        "Bread products":1.06,"Cereals":0.96,"Rice & pasta":1.15,
        "Whole fruit":1.09,"100% juice":0.86,
        "Potatoes":1.02,"Dark green vegetables":1.18,"Red/orange vegetables":1.13,
        "Poultry":1.12,"Eggs":1.06,"Beans":1.18,
    },
    36: {
        "Milk":0.69,"Yogurt":1.31,"Cheese":1.25,
        "Bread products":1.12,"Cereals":0.87,"Rice & pasta":1.30,
        "Whole fruit":1.18,"100% juice":0.69,
        "Potatoes":1.09,"Dark green vegetables":1.39,"Red/orange vegetables":1.26,
        "Poultry":1.28,"Eggs":1.12,"Beans":1.38,
    },
}

NUTRIENT_SUBGROUP_FACTORS = {
    "Vitamin D": {"Milk":1.35,"Yogurt":1.15,"Cheese":1.10,"Cereals":1.24,"Eggs":1.10},
    "Vitamin E": {"Whole fruit":1.20,"Dark green vegetables":1.34,"Red/orange vegetables":1.20,"Beans":1.18},
    "Potassium": {"Whole fruit":1.34,"Potatoes":1.36,"Dark green vegetables":1.24,"Milk":1.08},
    "Fiber": {"Bread products":1.24,"Cereals":1.18,"Whole fruit":1.38,"Dark green vegetables":1.32,"Beans":1.42},
}

item_order = {x: i for i, x in enumerate(base_df["food_item"].unique())}


def deterministic_factor(label, step, phase=0):
    idx = (sum(ord(c) for c in str(label)) + phase) % 7
    centered = idx - 3
    return 1.0 + centered * step


def subgroup_population_factor(subgroup, population):
    if population == "All participants":
        return 1.0
    phase = 2 if population == "Male" else 5
    return deterministic_factor(subgroup, 0.016, phase)


def item_age_factor(item, age):
    if age == 13:
        return 1.0
    centered = (item_order[item] % 7) - 3
    step = 0.020 if age == 24 else 0.041
    return max(0.78, 1.0 + centered * step)


def item_nutrient_factor(item, nutrient):
    phase = {"Vitamin D":1, "Vitamin E":3, "Potassium":5, "Fiber":7}[nutrient]
    return deterministic_factor(item, 0.020, phase)


anchor_versions = []
for age in ANCHOR_AGES:
    for nutrient in NUTRIENT_GROUP_FACTORS:
        for population in POPULATION_GROUP_FACTORS:
            temp = base_df.copy()
            temp["age_numeric"] = age
            temp["age_group"] = AGE_LABEL[age]
            temp["nutrient"] = nutrient
            temp["population"] = population

            temp["contribution"] = temp.apply(
                lambda r: r["contribution"]
                * GROUP_AGE_FACTORS[age][r["food_group"]]
                * NUTRIENT_GROUP_FACTORS[nutrient][r["food_group"]]
                * POPULATION_GROUP_FACTORS[population][r["food_group"]]
                * SUBGROUP_AGE_FACTORS.get(age, {}).get(r["food_subgroup"], 1.0)
                * NUTRIENT_SUBGROUP_FACTORS.get(nutrient, {}).get(r["food_subgroup"], 1.0)
                * subgroup_population_factor(r["food_subgroup"], population)
                * item_age_factor(r["food_item"], age)
                * item_nutrient_factor(r["food_item"], nutrient),
                axis=1,
            )
            anchor_versions.append(temp)

anchor_df = pd.concat(anchor_versions, ignore_index=True)

# ============================================================
# 3. MONTHLY LONGITUDINAL INTERPOLATION
# ============================================================
# This creates smooth but visibly changing mock trajectories from 13-36 months.
# The 13, 24 and 36 month values remain the anchors; intermediate points are
# only for demonstrating how a longitudinal dashboard could look.

MONTHS = list(range(13, 37))


def smoothstep(t):
    return t * t * (3 - 2 * t)


def interpolate_value(v0, v1, age, a0, a1, label):
    if age == a0:
        return v0
    if age == a1:
        return v1

    t = (age - a0) / (a1 - a0)
    s = smoothstep(t)
    base = v0 + (v1 - v0) * s

    # Small deterministic bend that returns to zero at each anchor.
    phase = (sum(ord(c) for c in str(label)) % 5) / 5.0
    direction = -1 if (sum(ord(c) for c in str(label)) % 2) else 1
    amplitude = 0.035 + 0.008 * (sum(ord(c) for c in str(label)) % 4)
    bend = direction * amplitude * math.sin(math.pi * t) * (0.65 + 0.35 * math.sin(math.pi * (t + phase)))

    return max(0.001, base * (1 + bend))


key_cols = ["nutrient", "population", "food_group", "food_subgroup", "food_item"]
monthly_rows = []

for keys, grp in anchor_df.groupby(key_cols, sort=False):
    nutrient, population, food_group, food_subgroup, food_item = keys
    values = dict(zip(grp["age_numeric"], grp["contribution"]))

    for age in MONTHS:
        if age <= 24:
            value = interpolate_value(values[13], values[24], age, 13, 24, food_item)
        else:
            value = interpolate_value(values[24], values[36], age, 24, 36, food_item)

        monthly_rows.append({
            "age_numeric": age,
            "age_group": f"{age} months",
            "nutrient": nutrient,
            "population": population,
            "food_group": food_group,
            "food_subgroup": food_subgroup,
            "food_item": food_item,
            "contribution": value,
        })

df = pd.DataFrame(monthly_rows)

# ============================================================
# 4. APP + DESIGN
# ============================================================

app = Dash(__name__)
app.title = "WIC Dietary Insights • V12.4"

PALETTE = [
    "#E66B55",  # coral
    "#547AA5",  # muted blue
    "#7AA66A",  # sage
    "#D6A64F",  # ochre
    "#8C77A8",  # muted violet
    "#59A6A0",  # teal
    "#C97991",  # rose
    "#7792C2",
    "#9AA55E",
    "#C98A56",
]


def hex_to_rgba(hex_color, alpha):
    h = hex_color.lstrip("#")
    r, g, b = tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"


app.index_string = r"""
<!DOCTYPE html>
<html>
<head>
    {%metas%}<title>{%title%}</title>{%favicon%}{%css%}
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
    <style>
        :root{--bg:#0A0D12;--surface:#12161D;--surface2:#1B212B;--border:#2A3240;--text:#F1EEE6;--muted:#929CAA;--accent:#D4A72C;--soft:rgba(212,167,44,.12)}
        *{box-sizing:border-box} html,body{margin:0;min-height:100%;background:var(--bg);color:var(--text)}
        body{font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
        .shell{max-width:1440px;margin:0 auto;padding:28px 40px 42px}.top{margin-bottom:26px}
        .eyebrow,.label{color:var(--muted);font:600 10px "JetBrains Mono",monospace;letter-spacing:.11em;text-transform:uppercase}
        .eyebrow{color:var(--accent);font-size:11px;letter-spacing:.14em;margin-bottom:8px}.title{margin:0;font-size:clamp(34px,4vw,48px);letter-spacing:-.04em;line-height:1.05}
        .subtitle{max-width:920px;margin:14px 0 0;color:#AAB2BF;font-size:14px;line-height:1.65}
        .panel,.filter,.kpi{background:var(--surface);border:1px solid var(--border);border-radius:16px}.filter{padding:18px;margin-bottom:20px}
        .filter-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.label{display:block;margin-bottom:7px}
        .kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-bottom:20px}.kpi{padding:19px;min-height:106px;transition:transform .18s cubic-bezier(.2,.8,.2,1),border-color .18s,background .18s,box-shadow .18s}
        .kpi:hover{transform:translateY(-3px);border-color:#3A4352;background:#151A22;box-shadow:0 10px 26px rgba(0,0,0,.18)}.kpi h3{margin:11px 0 0;font-size:20px}
        .hero{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(320px,.55fr);gap:20px}.chart-panel{padding:22px 20px 8px;min-width:0}.side{padding:22px;min-height:690px;display:flex;flex-direction:column}
        .chart-head,.break-head{display:flex;align-items:flex-end;justify-content:space-between;gap:12px}.chart-note,.break-note{color:var(--muted);font-size:11px}.break-note{font:500 9px "JetBrains Mono",monospace;text-transform:uppercase;letter-spacing:.08em}
        .break-list{display:flex;flex-direction:column;gap:6px;margin:12px 0 18px}.break-row{position:relative;overflow:hidden;border:1px solid transparent;border-radius:10px;padding:10px;background:transparent;color:var(--text);text-align:left;width:100%;transition:background .16s,border-color .16s,transform .16s,opacity .16s;cursor:pointer}
        .break-row:hover{background:var(--surface2);border-color:var(--border);transform:translateX(3px)}.break-row.isolated{background:var(--soft);border-color:rgba(212,167,44,.42)}.break-row.dimmed{opacity:.42}
        .bar{position:absolute;inset:0 auto 0 0;opacity:.08}.main,.sub{position:relative;z-index:1;display:flex;align-items:center}.main{gap:10px}.sub{justify-content:space-between;padding-left:19px;margin-top:4px;color:var(--muted);font-size:11px}
        .dot{width:9px;height:9px;border-radius:50%;flex:none}.name{flex:1;font-size:13px;font-weight:500;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.share,.value{font:500 11px "JetBrains Mono",monospace}.share{color:#B9C0CB}
        .divider{border:0;border-top:1px dashed var(--border);width:100%;margin:6px 0 18px}.crumb{color:#DFDCD3;font-size:13px;line-height:1.55;margin:10px 0 14px}
        .back{width:fit-content;padding:8px 13px;border:1px solid var(--border);border-radius:8px;background:var(--surface2);color:var(--text);font-weight:600;cursor:pointer;transition:transform .14s,border-color .14s,color .14s}.back:hover:not(:disabled){transform:translateY(-1px);border-color:var(--accent);color:var(--accent)}.back:disabled{opacity:.35;cursor:default}
        .instructions{margin-top:auto;padding:14px;background:var(--soft);border:1px solid rgba(212,167,44,.28);border-radius:11px;color:#DDD8CC;line-height:1.55;font-size:12px}
        .interaction-hint{margin-top:14px;padding-top:14px;border-top:1px dashed var(--border);color:var(--muted);font-size:11px;line-height:1.55}

        /* Dark Datawrapper-like interaction: crisp bands, subtle hover emphasis. */
        #area-chart .scatterlayer .trace,#area-chart .scatterlayer .trace path{cursor:pointer!important}
        #area-chart .spikeline{opacity:.08!important;stroke-width:.5px!important;stroke:#F1EEE6!important}
        #area-chart .hoverlayer .hovertext path{
            fill:#05070A!important;
            fill-opacity:.70!important;
            stroke:rgba(255,255,255,.12)!important;
            stroke-width:.7px!important;
            filter:drop-shadow(0 4px 10px rgba(0,0,0,.30));
        }
        #area-chart .hoverlayer .hovertext text{fill:#F7F4EC!important}
        #area-chart .scatterlayer .trace{transition:opacity .16s ease,filter .16s ease}
        #area-chart .scatterlayer .trace:hover{filter:brightness(1.035) saturate(1.05)}

        /* ---- Fully dark Dash dropdowns, including the portaled search panel ---- */
        .Select-control{background:#0F141B!important;border:1px solid var(--border)!important;color:var(--text)!important}
        .Select-value-label,.Select-input>input{color:var(--text)!important}
        .Select-menu-outer,.Select-menu,.Select-option{background:#11171F!important;color:#D8DDE5!important}
        .Select-option.is-focused{background:#1B222D!important;color:#FFFFFF!important}

        #nutrient-dropdown,#population-dropdown{
            --Dash-Fill-Inverse-Strong:#0F141B;--Dash-Fill-Inverse-Weak:#11171F;
            --Dash-Fill-Strong:#1B222D;--Dash-Fill-Weak:#151B24;
            --Dash-Text-Primary:#F1EEE6;--Dash-Text-Secondary:#AAB2BF;
            --Dash-Stroke-Strong:#3A4352;--Dash-Stroke-Weak:#2A3240;
            color:#F1EEE6!important;background:#0F141B!important;border-radius:9px!important;
        }
        #nutrient-dropdown > div,#population-dropdown > div,
        #nutrient-dropdown > div > div,#population-dropdown > div > div,
        #nutrient-dropdown [role="combobox"],#population-dropdown [role="combobox"],
        #nutrient-dropdown button,#population-dropdown button,
        #nutrient-dropdown input,#population-dropdown input{
            background-color:#0F141B!important;color:#F1EEE6!important;border-color:#2A3240!important;
        }
        [role="listbox"],[role="menu"]{
            background:#11171F!important;color:#D8DDE5!important;border:1px solid #303846!important;
            box-shadow:0 14px 30px rgba(0,0,0,.35)!important;
        }
        [role="option"]{background:#11171F!important;color:#D8DDE5!important;cursor:pointer!important}
        [role="option"]:hover,[role="option"][aria-selected="true"]{background:#1B222D!important;color:#FFFFFF!important}
        input[placeholder="Search"],input[placeholder="Search..."]{
            background:#0F141B!important;color:#F1EEE6!important;caret-color:#D4A72C!important;
            border:1px solid #3A4352!important;box-shadow:none!important;outline:none!important;
        }
        input[placeholder="Search"]::placeholder,input[placeholder="Search..."]::placeholder{color:#8F99A8!important;opacity:1!important}
        div:has(> input[placeholder="Search"]),div:has(> input[placeholder="Search..."]),
        div:has(input[placeholder="Search"]) > div,div:has(input[placeholder="Search..."]) > div,
        [role="listbox"] *:has(> input),[role="menu"] *:has(> input){
            background-color:#11171F!important;color:#F1EEE6!important;border-color:#303846!important;
        }
        [role="listbox"] input,[role="menu"] input{background-color:#0F141B!important;color:#F1EEE6!important;border-color:#3A4352!important}

        @media(max-width:980px){.hero{grid-template-columns:1fr}.kpis{grid-template-columns:repeat(2,minmax(0,1fr))}.side{min-height:auto}}
        @media(max-width:700px){.shell{padding:18px}.filter-grid,.kpis{grid-template-columns:1fr}}
    </style>
</head>
<body>{%app_entry%}<footer>{%config%}{%scripts%}{%renderer%}</footer>
<script>
(function(){
    const dropdownIds=['nutrient-dropdown','population-dropdown'];
    const dark='#0F141B', menu='#11171F', text='#F1EEE6', border='#2A3240';
    function important(el,prop,val){if(el&&el.style)el.style.setProperty(prop,val,'important');}
    function styleDropdowns(){
        dropdownIds.forEach(function(id){
            const root=document.getElementById(id); if(!root)return;
            important(root,'background-color',dark); important(root,'color',text);
            root.querySelectorAll('div,button,input,[role="combobox"]').forEach(function(el){
                const role=el.getAttribute('role'), cls=String(el.className||''), tag=el.tagName;
                const bg=window.getComputedStyle(el).backgroundColor;
                if(role==='combobox'||tag==='INPUT'||tag==='BUTTON'||cls.includes('Select')||cls.includes('control')||cls.includes('Control')||bg==='rgb(255, 255, 255)'){
                    important(el,'background-color',dark); important(el,'color',text); important(el,'border-color',border);
                }
            });
        });
        document.querySelectorAll('[role="listbox"],[role="menu"]').forEach(function(el){important(el,'background-color',menu);important(el,'color',text);important(el,'border-color','#303846');});
        document.querySelectorAll('[role="option"]').forEach(function(el){important(el,'background-color',menu);important(el,'color','#D8DDE5');});
        document.querySelectorAll('input[placeholder="Search"],input[placeholder="Search..."]').forEach(function(inp){
            important(inp,'background-color',dark);important(inp,'color',text);important(inp,'caret-color','#D4A72C');important(inp,'border-color','#3A4352');
            let node=inp.parentElement, depth=0;
            while(node&&depth<4&&node!==document.body){important(node,'background-color',menu);important(node,'color',text);important(node,'border-color','#303846');node=node.parentElement;depth++;}
        });
    }

    /* Reliable stacked-area drill-down.
       Plotly does not consistently emit plotly_click when the user clicks the
       interior of a filled stacked-area band. Bind to the actual SVG fill path
       as the primary route, and retain plotly_click as a fallback for line/edge
       clicks. Both routes send the real rendered trace name to Dash. */
    let lastAreaSend={label:null,time:0};

    function sendAreaLabel(label){
        if(!label) return;
        const now=Date.now();
        if(lastAreaSend.label===String(label) && (now-lastAreaSend.time)<280) return;
        lastAreaSend={label:String(label),time:now};
        if(window.dash_clientside && typeof window.dash_clientside.set_props==='function'){
            window.dash_clientside.set_props('area-click-store',{
                data:{label:String(label), nonce:now}
            });
        }
    }

    function traceFromFill(gd, target){
        if(!target || !target.closest) return null;
        const fill=target.closest('.js-fill');
        if(!fill) return null;
        const traceGroup=fill.closest('g.trace');
        if(!traceGroup) return null;
        const groups=Array.from(gd.querySelectorAll('.scatterlayer g.trace'));
        const idx=groups.indexOf(traceGroup);
        if(idx<0 || !gd.data || !gd.data[idx]) return null;
        return gd.data[idx];
    }

    function bindAreaClick(){
        const gd=document.querySelector('#area-chart .js-plotly-plot');
        if(!gd || gd.__wicAreaClickBound) return;
        gd.__wicAreaClickBound=true;

        /* PRIMARY: actual filled SVG band. This catches clicks anywhere in the area. */
        gd.addEventListener('click', function(ev){
            const tr=traceFromFill(gd, ev.target);
            if(!tr) return;
            const meta=tr.meta || {};
            sendAreaLabel(meta.drill_label || tr.name);
        }, true);

        /* FALLBACK: native Plotly event for clicks on lines / vertices. */
        if(typeof gd.on==='function'){
            gd.on('plotly_click', function(ev){
                if(!ev || !ev.points || !ev.points.length) return;
                const pt=ev.points[0] || {};
                const tr=pt.fullData || pt.data || {};
                const meta=tr.meta || {};
                sendAreaLabel(meta.drill_label || tr.name);
            });
        }
    }

    function apply(){styleDropdowns();bindAreaClick();}
    const obs=new MutationObserver(apply);
    obs.observe(document.documentElement,{childList:true,subtree:true});
    window.addEventListener('load',apply);
    document.addEventListener('click',function(){setTimeout(apply,0);});
    setInterval(apply,700);
})();
</script>
</body>
</html>
"""

# ============================================================
# 5. HELPERS
# ============================================================

def filter_data(nutrient, population):
    return df[(df["nutrient"] == nutrient) & (df["population"] == population)].copy()


def summarize_level(filtered, state):
    level = int((state or {}).get("level", 1))

    if level == 1:
        col = "food_group"
        working = filtered
        title = "Food-group contribution from 13 to 36 months"
        legend = "Food group"
    elif level == 2:
        col = "food_subgroup"
        working = filtered[filtered["food_group"] == state.get("food_group")]
        title = f"{state.get('food_group')} — subgroup contribution from 13 to 36 months"
        legend = "Food subgroup"
    else:
        col = "food_item"
        working = filtered[
            (filtered["food_group"] == state.get("food_group"))
            & (filtered["food_subgroup"] == state.get("food_subgroup"))
        ]
        title = f"{state.get('food_subgroup')} — individual foods from 13 to 36 months"
        legend = "Individual food"

    if working.empty:
        return pd.DataFrame(), col, title, legend

    g = working.groupby(["age_numeric", col], as_index=False)["contribution"].sum()
    g["total_at_age"] = g.groupby("age_numeric")["contribution"].transform("sum")
    g["share"] = 100 * g["contribution"] / g["total_at_age"]
    return g, col, title, legend


def valid_labels_for_state(filtered, state):
    g, col, _, _ = summarize_level(filtered, state)
    if g.empty:
        return []
    return g.groupby(col)["share"].mean().sort_values(ascending=False).index.astype(str).tolist()


def make_figure(filtered, state, isolated_label=None):
    g, col, title, legend_title = summarize_level(filtered, state)

    if g.empty:
        fig = go.Figure()
        fig.update_layout(
            paper_bgcolor="#12161D", plot_bgcolor="#12161D",
            font=dict(color="#F1EEE6", family="Inter, Arial, sans-serif"),
            annotations=[dict(text="No data for this selection", x=.5, y=.5, showarrow=False, font=dict(size=16, color="#929CAA"))],
            xaxis=dict(visible=False), yaxis=dict(visible=False), margin=dict(t=60,b=40,l=40,r=40)
        )
        return fig, g, col

    labels = g.groupby(col)["share"].mean().sort_values(ascending=False).index.astype(str).tolist()
    fig = go.Figure()

    for i, label in enumerate(labels):
        t = g[g[col].astype(str) == label].sort_values("age_numeric").copy()
        color = PALETTE[i % len(PALETTE)]
        dimmed = isolated_label is not None and label != isolated_label

        # Use customdata for contribution while y remains the 100% share.
        custom = [[float(v), label] for v in t["contribution"]]

        fig.add_trace(go.Scatter(
            x=t["age_numeric"],
            y=t["share"],
            name=label,
            mode="lines",
            stackgroup="one",
            line=dict(
                width=1.0 if label != isolated_label else 1.8,
                shape="spline",
                smoothing=.60,
                color=hex_to_rgba(color, .92),
            ),
            fillcolor=hex_to_rgba(color, .72 if not dimmed else .12),
            opacity=.95 if not dimmed else .20,
            customdata=custom,
            meta={"drill_label": label, "role": "area"},
            hoveron="points+fills",
            hovertemplate=(
                "<b>%{fullData.name}</b><br>"
                "Age: %{x:.0f} months<br>"
                "Share: %{y:.1f}%<br>"
                "Contribution: %{customdata[0]:.1f}"
                "<extra></extra>"
            ),
        ))

    fig.update_layout(
        title=dict(text=title, x=.012, xanchor="left", font=dict(size=20, color="#F1EEE6")),
        paper_bgcolor="#12161D",
        plot_bgcolor="#12161D",
        font=dict(family="Inter, Arial, sans-serif", color="#D8DDE5"),

        # Single-band hover: only the food group/subgroup/item under the cursor is shown.
        # A very light vertical spike still gives users a timepoint guide without
        # obscuring the stacked areas.
        hovermode="closest",
        hoverdistance=35,
        spikedistance=-1,
        clickmode="event+select",
        hoverlabel=dict(
            bgcolor="rgba(18,22,29,0.08)",
            bordercolor="rgba(212,167,44,0.22)",
            font=dict(color="#F1EEE6", size=12, family="Inter, Arial, sans-serif"),
            namelength=-1,
        ),

        xaxis=dict(
            title=None,
            tickmode="array",
            tickvals=[13, 16, 20, 24, 28, 32, 36],
            ticktext=["13", "16", "20", "24", "28", "32", "36"],
            range=[13, 36],
            showgrid=False,
            zeroline=False,
            showline=True,
            linecolor="#3A4352",
            linewidth=1,
            tickfont=dict(color="#AAB2BF", size=11),
            ticks="outside",
            tickcolor="#667180",
            fixedrange=True,
            showspikes=True,
            spikecolor="rgba(241,238,230,0.08)",
            spikethickness=0.05,
            spikedash="solid",
            spikemode="across",
            spikesnap="cursor",
        ),
        yaxis=dict(
            title=None,
            range=[0, 100],
            tickvals=[0, 20, 40, 60, 80, 100],
            ticktext=["0%", "20%", "40%", "60%", "80%", "100%"],
            gridcolor="rgba(255,255,255,0.075)",
            gridwidth=1,
            zeroline=False,
            showline=False,
            tickfont=dict(color="#929CAA", size=10),
            fixedrange=True,
        ),
        legend=dict(
            title=None,
            orientation="h",
            yanchor="bottom", y=-.19,
            x=0,
            font=dict(size=11, color="#AAB2BF"),
            bgcolor="rgba(0,0,0,0)",
            itemclick=False,
            itemdoubleclick=False,
        ),
        margin=dict(t=74, r=22, b=100, l=48),
        transition=dict(duration=380, easing="cubic-in-out"),
        uirevision=f"{state.get('level')}-{state.get('food_group')}-{state.get('food_subgroup')}",
        meta={"trace_labels": labels, "isolated_label": isolated_label},
    )

    return fig, g, col


def breakdown_rows(g, col, isolated_label=None):
    if g.empty:
        return [html.Div("No data", style={"color":"#929CAA"})]

    s = (
        g.groupby(col, as_index=False)
        .agg(mean_share=("share", "mean"), mean_value=("contribution", "mean"))
        .sort_values("mean_share", ascending=False)
        .reset_index(drop=True)
    )

    rows = []
    for i, r in s.iterrows():
        label = str(r[col])
        c = PALETTE[i % len(PALETTE)]
        classes = ["break-row"]
        if isolated_label:
            classes.append("isolated" if label == isolated_label else "dimmed")

        rows.append(
            html.Button(
                id={"type":"area-breakdown-row", "index":label},
                n_clicks=0,
                className=" ".join(classes),
                title=f"Click to {'clear isolation' if label == isolated_label else 'isolate'} {label}",
                children=[
                    html.Div(className="bar", style={"width":f"{min(r['mean_share'],100):.1f}%", "backgroundColor":c}),
                    html.Div(className="main", children=[
                        html.Span(className="dot", style={"backgroundColor":c}),
                        html.Span(label, className="name"),
                        html.Span(f"{r['mean_share']:.1f}%", className="share"),
                    ]),
                    html.Div(className="sub", children=[
                        html.Span("Mean contribution"),
                        html.Span(f"{r['mean_value']:.1f}", className="value"),
                    ]),
                ],
            )
        )
    return rows

# ============================================================
# 6. LAYOUT
# ============================================================

app.layout = html.Div(className="shell", children=[
    html.Div(className="top", children=[
        html.Div("Longitudinal nutrition analytics", className="eyebrow"),
        html.H1("WIC Dietary Insights", className="title"),
        html.P(
            "Explore how food contributions change across early childhood. Each vertical time point sums to 100%. "
            "Hover for a vertical reading guide; click any colored band to drill from food groups to subgroups to individual foods.",
            className="subtitle",
        ),
    ]),

    html.Div(className="filter", children=[
        html.Div(className="filter-grid", children=[
            html.Div([
                html.Label("Nutrient", className="label"),
                dcc.Dropdown(
                    id="nutrient-dropdown",
                    options=[{"label":x, "value":x} for x in sorted(df["nutrient"].unique())],
                    value="Vitamin D", clearable=False,
                ),
            ]),
            html.Div([
                html.Label("Population", className="label"),
                dcc.Dropdown(
                    id="population-dropdown",
                    options=[{"label":x, "value":x} for x in sorted(df["population"].unique())],
                    value="All participants", clearable=False,
                ),
            ]),
        ])
    ]),

    dcc.Store(id="drill-state", data={"level":1, "food_group":None, "food_subgroup":None}),
    dcc.Store(id="area-isolate-state", data={"label":None}),
    dcc.Store(id="area-click-store", data={"label":None, "nonce":0}),

    html.Div(className="kpis", children=[
        html.Div(className="kpi", children=[html.Div("Current level", className="label"), html.H3("Food group", id="level-card")]),
        html.Div(className="kpi", children=[html.Div("Selected group", className="label"), html.H3("None", id="group-card")]),
        html.Div(className="kpi", children=[html.Div("Selected subgroup", className="label"), html.H3("None", id="subgroup-card")]),
        html.Div(className="kpi", children=[html.Div("Composition", className="label"), html.H3("100% at each month", id="share-card")]),
    ]),

    html.Div(className="hero", children=[
        html.Div(className="panel chart-panel", children=[
            html.Div(className="chart-head", children=[
                html.Div("100% stacked longitudinal composition", className="label"),
                html.Div("Transitioning from 13 → 36 months", className="chart-note"),
            ]),
            dcc.Graph(
                id="area-chart",
                config={
                    "displayModeBar":False,
                    "displaylogo":False,
                    "responsive":True,
                    "scrollZoom":False,
                },
                style={"height":"620px"},
                clear_on_unhover=True,
            ),
        ]),

        html.Div(className="panel side", children=[
            html.Div(className="break-head", children=[
                html.Div(id="breakdown-title", children="Current breakdown", className="label"),
                html.Div("Click to isolate", className="break-note"),
            ]),
            html.Div(id="breakdown-list", className="break-list"),
            html.Hr(className="divider"),
            html.Div("Drill-down path", className="label"),
            html.Div("Food groups", id="breadcrumb", className="crumb"),
            html.Button("← Back", id="back-button", n_clicks=0, disabled=True, className="back"),
            html.Div(
                "Level 1: Click directly inside a food-group band to view its food subgroups over time.",
                id="instruction-box", className="instructions"
            ),
            html.Div(
                "Hover: a subtle guide marks the month and the glass tooltip reports only the band under the cursor. "
                "Click anywhere inside a colored band to drill. Sidebar: click a row to isolate or release a series.",
                className="interaction-hint"
            ),
        ]),
    ]),
])

# ============================================================
# 7. SIDEBAR ISOLATION CALLBACK
# ============================================================

@app.callback(
    Output("area-isolate-state", "data"),
    Input({"type":"area-breakdown-row", "index":ALL}, "n_clicks"),
    State("area-isolate-state", "data"),
    prevent_initial_call=True,
)
def update_isolation(_clicks, isolate_state):
    triggered = ctx.triggered_id
    if not isinstance(triggered, dict) or triggered.get("type") != "area-breakdown-row":
        return isolate_state

    label = str(triggered.get("index"))
    current = (isolate_state or {}).get("label")
    return {"label": None if current == label else label}

# ============================================================
# 8. RELIABLE THREE-LEVEL DRILL-DOWN CALLBACK
# ============================================================

@app.callback(
    Output("area-chart", "figure"),
    Output("drill-state", "data"),
    Output("back-button", "disabled"),
    Output("breadcrumb", "children"),
    Output("level-card", "children"),
    Output("group-card", "children"),
    Output("subgroup-card", "children"),
    Output("share-card", "children"),
    Output("breakdown-title", "children"),
    Output("breakdown-list", "children"),
    Output("instruction-box", "children"),

    Input("area-click-store", "data"),
    Input("back-button", "n_clicks"),
    Input("nutrient-dropdown", "value"),
    Input("population-dropdown", "value"),
    Input("area-isolate-state", "data"),

    State("drill-state", "data"),
    State("area-chart", "figure"),
)
def update_dashboard(area_click, back_clicks, nutrient, population, isolate_state, state, current_figure):
    filtered = filter_data(nutrient, population)
    triggered = ctx.triggered_id

    if not state:
        state = {"level":1, "food_group":None, "food_subgroup":None}

    if triggered in ["nutrient-dropdown", "population-dropdown"]:
        state = {"level":1, "food_group":None, "food_subgroup":None}

    elif triggered == "back-button":
        if state.get("level") == 3:
            state = {"level":2, "food_group":state.get("food_group"), "food_subgroup":None}
        elif state.get("level") == 2:
            state = {"level":1, "food_group":None, "food_subgroup":None}

    elif triggered == "area-click-store" and area_click:
        label = area_click.get("label")
        if label is not None:
            label = str(label)

        valid_labels = valid_labels_for_state(filtered, state)

        if label in valid_labels:
            if state.get("level") == 1:
                state = {"level":2, "food_group":label, "food_subgroup":None}
            elif state.get("level") == 2:
                state = {"level":3, "food_group":state.get("food_group"), "food_subgroup":label}
            # Level 3 is terminal.

    # Defensive validation prevents empty states after any filter or stale click.
    if state.get("level") >= 2:
        level1_labels = valid_labels_for_state(filtered, {"level":1, "food_group":None, "food_subgroup":None})
        if state.get("food_group") not in level1_labels:
            state = {"level":1, "food_group":None, "food_subgroup":None}

    if state.get("level") == 3:
        level2_state = {"level":2, "food_group":state.get("food_group"), "food_subgroup":None}
        level2_labels = valid_labels_for_state(filtered, level2_state)
        if state.get("food_subgroup") not in level2_labels:
            state = level2_state

    isolated_label = (isolate_state or {}).get("label")
    current_labels = valid_labels_for_state(filtered, state)
    active_isolate = isolated_label if isolated_label in current_labels else None

    fig, g, col = make_figure(filtered, state, active_isolate)
    rows = breakdown_rows(g, col, active_isolate)

    if state.get("level") == 1:
        return (
            fig, state, True, "Food groups", "Food group", "None", "None", "100% at each month",
            "Food-group breakdown", rows,
            "Level 1: Click directly inside a food-group band to view its food subgroups over time."
        )

    if state.get("level") == 2:
        group = state.get("food_group")
        return (
            fig, state, False, f"Food groups  >  {group}", "Food subgroup", group, "None", "100% within group",
            f"{group} breakdown", rows,
            "Level 2: Click directly inside a subgroup band to view the individual foods within it over time."
        )

    group = state.get("food_group")
    sub = state.get("food_subgroup")
    return (
        fig, state, False, f"Food groups  >  {group}  >  {sub}", "Individual food", group, sub, "100% within subgroup",
        f"{sub} breakdown", rows,
        f"Level 3: Individual foods within {sub}. Use Back to return."
    )


if __name__ == "__main__":
    app.run(debug=True)
