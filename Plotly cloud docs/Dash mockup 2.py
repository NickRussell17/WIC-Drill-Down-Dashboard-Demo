# %%============================================================
# 0. Import libraries
# ============================================================
# Install in bash terminal and restart (pip3 for Mac/Linux, pip for Windows)
# %% pip install dash
import pandas as pd
import plotly.express as px

from dash import (
    Dash,
    dcc,
    html,
    Input,
    Output,
    State,
    ctx
)

# %% ============================================================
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

# %% ============================================================
# 2. CREATE DATAFRAME
# ============================================================
df = pd.DataFrame(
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
# View data set and inspect the structure and variable types
df

# %% ============================================================
# Inspect the structure and variable types
# ============================================================
#Display the first few rows of the DataFrame
#df.head()
#Display the data types of each column
#print(df.dtypes)
#Display summary statistics for numerical columns
#print(df.describe())
#Display full dataset
#print(df.to_string(index=False))

# %% ============================================================
# 3. CREATE MOCK FILTER VARIATIONS
# ============================================================
# This section uses dummy data so replace with actual data to filter and visualize.
# This section just creates additional values so the filters
# ------------------------------------------------------------
# AGE VARIATIONS
# ------------------------------------------------------------
# Creating new columns with different values for different ages groups
# Actual data of dataframes for each age group will be added to the list. 
age_versions = [df] #add to list containing the original dataframe.

# Looping function to define new ages and their multipliers for contribution values.
# Python dictionary stores; Key (age): value pairs of age groups and their corresponding multipliers for contribution values.
for age, multiplier in { 
    "24 months": 0.95,
    "36 months": 0.90
}.items(): #calls the items() method to retrieve key-value pairs from the dictionary.

    #Creating a copy of the original dataframe to avoid modifying the original dataset directly.
    temp = df.copy()
    # Adding a new column to the copied dataframe to store the current age group information.
    temp["age_group"] = age

    temp["contribution"] = (
        temp["contribution"] * multiplier
    )
    # Appending (adding to the end of the list) the modified dataframe to the list of age versions.
    age_versions.append(temp)

# Concatenating (combining) all the dataframes in the age_versions list into a single dataframe, ignoring the original index values and creating a new continuous index for the combined dataframe.
df = pd.concat(
    age_versions,
    ignore_index=True
)

# ------------------------------------------------------------
# NUTRIENT VARIATIONS
# ------------------------------------------------------------

base_age_data = df.copy()

nutrient_versions = [base_age_data]

for nutrient, multiplier in {
    "Vitamin E": 0.80,
    "Potassium": 1.15,
    "Fiber": 0.70
}.items():

    temp = base_age_data.copy()

    temp["nutrient"] = nutrient

    temp["contribution"] = (
        temp["contribution"] * multiplier
    )

    nutrient_versions.append(temp)


df = pd.concat(
    nutrient_versions,
    ignore_index=True
)


# ------------------------------------------------------------
# POPULATION VARIATIONS
# ------------------------------------------------------------

base_population_data = df.copy()

population_versions = [base_population_data]

for population, multiplier in {
    "Male": 1.03,
    "Female": 0.97
}.items():

    temp = base_population_data.copy()

    temp["population"] = population

    temp["contribution"] = (
        temp["contribution"] * multiplier
    )

    population_versions.append(temp)


df = pd.concat(
    population_versions,
    ignore_index=True
)

# %% View complete data set
df

# %% ============================================================
# 4. CREATE DASH APP
# ============================================================
app = Dash(__name__)
app.title = "Interactive Drill Down Dashboard Mockup"

# ============================================================
# 5. APP LAYOUT
# ============================================================

# %% ============================================================
# 4. APP LAYOUT
# ============================================================
# Embedding html in dash app layout to create a user interface for the dashboard.
# This makes you contsruct html inside the dash app layout in python.
# Html creates the structre and content of the dashboard, while CSS styles the visual appearance and layout of the elements.
# Dcc creates interactive components such as dropdowns, graphs, and buttons that allow users to interact with the dashboard and explore the data.
# The layout includes a title, instructions, filters, KPI cards, breadcrumb navigation, a back button, a donut chart, and an instruction box. 
# The layout is styled using CSS properties to enhance the visual appearance and user experience of the dashboard.
app.layout = html.Div(

    style={
        "fontFamily": "Inter, Arial, sans-serif",
        "maxWidth": "1200px",
        "margin": "0 auto",
        "padding": "30px"
    },
    # This creates a container div that holds all the elements of the dashboard. More like a div container
    children=[

        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------
        # Level 1 heading for dashboard title
        html.H1(
            "Interactive Drill-Down Dashboard"
        ),
        #
        html.P(
            """
            Click a food group to view its subgroups,
            then click a subgroup to view individual foods.
            """,
            style={
                "color": "#666",
                "marginBottom": "30px"
            }
        ),


        # ----------------------------------------------------
        # FILTERS
        # ----------------------------------------------------

        html.Div(

            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(3, 1fr)",
                "gap": "20px",
                "marginBottom": "25px"
            },

            children=[

                html.Div([

                    html.Label("Age group"),

                    dcc.Dropdown(
                        id="age-dropdown",

                        options=[
                            {"label": x, "value": x}
                            for x in sorted(
                                df["age_group"].unique()
                            )
                        ],

                        value="13 months",

                        clearable=False
                    )

                ]),


                html.Div([

                    html.Label("Nutrient"),

                    dcc.Dropdown(
                        id="nutrient-dropdown",

                        options=[
                            {"label": x, "value": x}
                            for x in sorted(
                                df["nutrient"].unique()
                            )
                        ],

                        value="Vitamin D",

                        clearable=False
                    )

                ]),


                html.Div([

                    html.Label("Population"),

                    dcc.Dropdown(
                        id="population-dropdown",

                        options=[
                            {"label": x, "value": x}
                            for x in sorted(
                                df["population"].unique()
                            )
                        ],

                        value="All participants",

                        clearable=False
                    )

                ])

            ]
        ),


        # ====================================================
        # 5. STORE DRILL-DOWN STATE
        # ====================================================

        dcc.Store(

            id="drill-state",

            data={
                "level": 1,
                "food_group": None,
                "food_subgroup": None
            }

        ),


        # ----------------------------------------------------
        # KPI CARDS
        # ----------------------------------------------------

        html.Div(

            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(4, 1fr)",
                "gap": "15px",
                "marginBottom": "25px"
            },

            children=[

                html.Div(
                    style={
                        "border": "1px solid #ddd",
                        "borderRadius": "12px",
                        "padding": "16px"
                    },

                    children=[
                        html.Div(
                            "Current level",
                            style={"color": "#777"}
                        ),

                        html.H3(
                            id="level-card",
                            children="Food group"
                        )
                    ]
                ),


                html.Div(
                    style={
                        "border": "1px solid #ddd",
                        "borderRadius": "12px",
                        "padding": "16px"
                    },

                    children=[
                        html.Div(
                            "Selected group",
                            style={"color": "#777"}
                        ),

                        html.H3(
                            id="group-card",
                            children="None"
                        )
                    ]
                ),


                html.Div(
                    style={
                        "border": "1px solid #ddd",
                        "borderRadius": "12px",
                        "padding": "16px"
                    },

                    children=[
                        html.Div(
                            "Selected subgroup",
                            style={"color": "#777"}
                        ),

                        html.H3(
                            id="subgroup-card",
                            children="None"
                        )
                    ]
                ),


                html.Div(
                    style={
                        "border": "1px solid #ddd",
                        "borderRadius": "12px",
                        "padding": "16px"
                    },

                    children=[
                        html.Div(
                            "Current contribution",
                            style={"color": "#777"}
                        ),

                        html.H3(
                            id="contribution-card",
                            children="100%"
                        )
                    ]
                )

            ]
        ),


        # ----------------------------------------------------
        # BREADCRUMB
        # ----------------------------------------------------

        html.Div(

            id="breadcrumb",

            children="Food groups",

            style={
                "fontWeight": "bold",
                "marginBottom": "15px"
            }

        ),


        # ----------------------------------------------------
        # BACK BUTTON
        # ----------------------------------------------------

        html.Button(

            "← Back",

            id="back-button",

            n_clicks=0,

            disabled=True,

            style={
                "padding": "10px 18px",
                "border": "1px solid #ccc",
                "borderRadius": "8px",
                "backgroundColor": "white",
                "cursor": "pointer",
                "marginBottom": "20px"
            }
        ),


        # ----------------------------------------------------
        # DONUT CHART
        # ----------------------------------------------------

        dcc.Graph(

            id="donut-chart",

            config={
                "displayModeBar": True,
                "displaylogo": False
            }

        ),


        # ----------------------------------------------------
        # INSTRUCTIONS
        # ----------------------------------------------------

        html.Div(

            id="instruction-box",

            style={
                "padding": "15px",
                "backgroundColor": "#f5f5f5",
                "borderRadius": "10px",
                "marginTop": "20px"
            },

            children=(
                "Click a food group to begin drilling down."
            )

        )

    ]
)

# %%# ============================================================
# 6. FILTER FUNCTION
# ============================================================
def filter_data(
    age,
    nutrient,
    population
):

    filtered = df[

        (df["age_group"] == age)

        &

        (df["nutrient"] == nutrient)

        &

        (df["population"] == population)

    ].copy()

    return filtered



# %%
# ============================================================
# 7. CALLBACK
# ============================================================

@app.callback(

    Output(
        "donut-chart",
        "figure"
    ),

    Output(
        "drill-state",
        "data"
    ),

    Output(
        "back-button",
        "disabled"
    ),

    Output(
        "breadcrumb",
        "children"
    ),

    Output(
        "level-card",
        "children"
    ),

    Output(
        "group-card",
        "children"
    ),

    Output(
        "subgroup-card",
        "children"
    ),

    Output(
        "contribution-card",
        "children"
    ),

    Output(
        "instruction-box",
        "children"
    ),


    Input(
        "donut-chart",
        "clickData"
    ),

    Input(
        "back-button",
        "n_clicks"
    ),

    Input(
        "age-dropdown",
        "value"
    ),

    Input(
        "nutrient-dropdown",
        "value"
    ),

    Input(
        "population-dropdown",
        "value"
    ),


    State(
        "drill-state",
        "data"
    )

)


def update_dashboard(

    click_data,

    back_clicks,

    age,

    nutrient,

    population,

    drill_state

):


    # --------------------------------------------------------
    # FILTER DATA
    # --------------------------------------------------------

    filtered = filter_data(
        age,
        nutrient,
        population
    )


    # Determine which component triggered callback

    triggered_id = ctx.triggered_id


    # ========================================================
    # RESET TO LEVEL 1 WHEN FILTER CHANGES
    # ========================================================

    if triggered_id in [

        "age-dropdown",

        "nutrient-dropdown",

        "population-dropdown"

    ]:

        drill_state = {

            "level": 1,

            "food_group": None,

            "food_subgroup": None

        }


    # ========================================================
    # BACK BUTTON
    # ========================================================

    if triggered_id == "back-button":

        # Level 3 → Level 2

        if drill_state["level"] == 3:

            drill_state = {

                "level": 2,

                "food_group":
                    drill_state["food_group"],

                "food_subgroup": None

            }


        # Level 2 → Level 1

        elif drill_state["level"] == 2:

            drill_state = {

                "level": 1,

                "food_group": None,

                "food_subgroup": None

            }


    # ========================================================
    # HANDLE DONUT CLICK
    # ========================================================

    if (

        triggered_id == "donut-chart"

        and

        click_data is not None

    ):


        clicked_label = (

            click_data["points"][0]["label"]

        )


        # ----------------------------------------------------
        # LEVEL 1 → LEVEL 2
        # ----------------------------------------------------

        if drill_state["level"] == 1:

            drill_state = {

                "level": 2,

                "food_group":
                    clicked_label,

                "food_subgroup":
                    None

            }


        # ----------------------------------------------------
        # LEVEL 2 → LEVEL 3
        # ----------------------------------------------------

        elif drill_state["level"] == 2:

            drill_state = {

                "level": 3,

                "food_group":
                    drill_state["food_group"],

                "food_subgroup":
                    clicked_label

            }


    # ========================================================
    # LEVEL 1
    # FOOD GROUP
    # ========================================================

    if drill_state["level"] == 1:


        chart_data = (

            filtered

            .groupby(
                "food_group",
                as_index=False
            )

            ["contribution"]

            .sum()

        )


        fig = px.pie(

            chart_data,

            names="food_group",

            values="contribution",

            hole=0.55,

            title=(
                f"{nutrient} contribution "
                "by food group"
            )

        )


        fig.update_traces(

            textposition="inside",

            textinfo="label+percent",

            hovertemplate=(

                "<b>%{label}</b><br>"

                "Contribution: "
                "%{value:.1f}<br>"

                "Share: %{percent}"

                "<extra></extra>"

            )

        )


        fig.update_layout(

            legend_title_text="Food group",

            margin=dict(
                t=70,
                b=20,
                l=20,
                r=20
            )

        )


        total = (
            chart_data["contribution"].sum()
        )


        return (

            fig,

            drill_state,

            True,

            "Food groups",

            "Food group",

            "None",

            "None",

            f"{total:.1f}",

            (
                "Level 1: Click a food group "
                "to view its food subgroups."
            )

        )


    # ========================================================
    # LEVEL 2
    # FOOD SUBGROUP
    # ========================================================

    if drill_state["level"] == 2:


        selected_group = (
            drill_state["food_group"]
        )


        subgroup_data = filtered[

            filtered["food_group"]
            == selected_group

        ]


        chart_data = (

            subgroup_data

            .groupby(
                "food_subgroup",
                as_index=False
            )

            ["contribution"]

            .sum()

        )


        fig = px.pie(

            chart_data,

            names="food_subgroup",

            values="contribution",

            hole=0.55,

            title=(

                f"{selected_group}: "
                "Food subgroups"

            )

        )


        fig.update_traces(

            textposition="inside",

            textinfo="label+percent",

            hovertemplate=(

                "<b>%{label}</b><br>"

                "Contribution: "
                "%{value:.1f}<br>"

                "Share within group: "
                "%{percent}"

                "<extra></extra>"

            )

        )


        fig.update_layout(

            legend_title_text=(
                "Food subgroup"
            ),

            margin=dict(
                t=70,
                b=20,
                l=20,
                r=20
            )

        )


        total = (
            chart_data["contribution"].sum()
        )


        breadcrumb = (

            f"Food groups  >  "
            f"{selected_group}"

        )


        return (

            fig,

            drill_state,

            False,

            breadcrumb,

            "Food subgroup",

            selected_group,

            "None",

            f"{total:.1f}",

            (
                "Level 2: Click a food "
                "subgroup to view the "
                "individual foods within it."
            )

        )


    # ========================================================
    # LEVEL 3
    # INDIVIDUAL FOOD
    # ========================================================

    selected_group = (
        drill_state["food_group"]
    )


    selected_subgroup = (
        drill_state["food_subgroup"]
    )


    food_data = filtered[

        (
            filtered["food_group"]
            == selected_group
        )

        &

        (
            filtered["food_subgroup"]
            == selected_subgroup
        )

    ]


    chart_data = (

        food_data

        .groupby(
            "food_item",
            as_index=False
        )

        ["contribution"]

        .sum()

    )


    fig = px.pie(

        chart_data,

        names="food_item",

        values="contribution",

        hole=0.55,

        title=(

            f"{selected_subgroup}: "
            "Individual foods"

        )

    )


    fig.update_traces(

        textposition="inside",

        textinfo="label+percent",

        hovertemplate=(

            "<b>%{label}</b><br>"

            "Contribution: "
            "%{value:.1f}<br>"

            "Share within subgroup: "
            "%{percent}"

            "<extra></extra>"

        )

    )


    fig.update_layout(

        legend_title_text=(
            "Individual food"
        ),

        margin=dict(
            t=70,
            b=20,
            l=20,
            r=20
        )

    )


    total = (
        chart_data["contribution"].sum()
    )


    breadcrumb = (

        f"Food groups  >  "

        f"{selected_group}  >  "

        f"{selected_subgroup}"

    )


    return (

        fig,

        drill_state,

        False,

        breadcrumb,

        "Individual food",

        selected_group,

        selected_subgroup,

        f"{total:.1f}",

        (
            "Level 3: You are viewing "
            "the individual foods within "
            f"{selected_subgroup}. "
            "Use Back to return."
        )

    )

# %% ============================================================
# 8. RUN APP
# ============================================================
if __name__ == "__main__":

    app.run(
        debug=True
    )
