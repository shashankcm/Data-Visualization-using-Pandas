import pandas as pd
import kaleido
import plotly.express as px

df_population = pd.read_csv("population_total.csv")
# drop rows with missing values
df_population.dropna(inplace=True)
# pivot the table
df_pivot = df_population.pivot(index="year", columns="country", values="population")
df_pivot = df_pivot[['United States', 'India', 'China', 'Indonesia', 'Brazil']]

## Line Plot
fig = px.line(
    df_pivot, 
    x=df_pivot.index, 
    y=df_pivot.columns,
    title="Population of 1955-2020",
    labels={"year": "Year", "value": "Population", "country": "Country"},
    template="plotly_white"  # Similar to the clean 'pearl' theme
)
fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_line.png")
#fig.show()

## Bar Plot
fig = px.bar(
    df_pivot,
    x=df_pivot.index,
    y=df_pivot.columns,
    title="Population of 1955-2020",
    labels={"year": "Year", "value": "Population", "country": "Country"},
    template="plotly_white"  # Similar to the clean 'pearl' theme
)
fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_bar.png")
#fig.show()

### Bar Plot for select year(s)
df_pivot_2020 = df_pivot[df_pivot.index.isin([2020])]
df_pivot_2020 = df_pivot_2020.T.reset_index()
df_pivot_2020.columns = ["country", "population"]
fig = px.bar(
    df_pivot_2020,
    x="country",
    y="population",
    title="Population of 2020",
    labels={"x": "Country", "y": "Population"},
    template="plotly_white",  # Similar to the clean 'pearl' theme
    color="country"
)
fig.update_layout(
    xaxis_title="Country",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_bar_2020.png")
#fig.show()

### Bar plot grouped by "n" variables
df_pivot_sample = df_pivot[df_pivot.index.isin([1980, 1990, 2000, 2010, 2020])].reset_index()
df_pivot_sample = df_pivot_sample.melt(id_vars='year', var_name='country', value_name='population')
fig = px.bar(
    df_pivot_sample,
    x="year",
    y="population",
    barmode="group",
    title="Population of 1980, 1990, 2000, 2010, 2020",
    labels={"year": "Year", "value": "Population", "country": "Country"},
    template="plotly_white",
    color="country"
)
fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_bar_1980_1990_2000_2010_2020.png")
#fig.show()

## Pie Chart
fig = px.pie(
    df_pivot_2020,
    names="country",
    values="population",
    title="Population of 2020",
    labels={"x": "Country", "y": "Population"},
    template="plotly_white",
    color="country"
)
fig.update_layout(
    xaxis_title="Country",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_pie_2020.png")
#fig.show()

## Box Plot
df_pivot_US = df_pivot["United States"].reset_index().melt(
    id_vars="year", var_name="country", value_name="population"
)
fig = px.box(
    df_pivot_US,
    x="country",
    y="population",
    color="country",
    title="US Population of 1955-2020",
    template="plotly_white",
)
fig.update_layout(
    xaxis_title="Country",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_us_box.png")
#fig.show()

## Box Plot for Multiple Variables
df_pivot_box = df_pivot.reset_index().melt(
    id_vars="year", var_name="country", value_name="population"
)
fig = px.box(
    df_pivot_box,
    x="country",
    y="population",
    color="country",
    title="Population Distribution by Country (1955-2020)",
    template="plotly_white",
)
fig.update_layout(
    xaxis_title="Country",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_box.png")
#fig.show()

## Histogram
fig = px.histogram(
    df_pivot_box,
    x="country",
    y="population",
    color="country",
    title="Population Distribution by Country (1955-2020)",
    template="plotly_white",
)
fig.update_layout(
    xaxis_title="Country",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_hist.png")
#fig.show()

## Scatter Plot
fig = px.scatter(
    df_pivot_box,
    x="year",
    y="population",
    color="country",
    title="Population Distribution by Country (1955-2020)",
    template="plotly_white",
)
fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Population",
    legend_title="Country"
)
fig.write_image("population_scatter.png")
#fig.show()
