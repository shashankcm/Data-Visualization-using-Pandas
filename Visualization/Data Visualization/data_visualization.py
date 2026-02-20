import pandas as pd
import matplotlib.pyplot as plt
df_population = pd.read_csv("population_total.csv")

# drop rows with missing values
df_population.dropna(inplace=True)
# pivot the table
df_pivot = df_population.pivot(index="year", columns="country", values="population")
df_pivot = df_pivot[['United States', 'India', 'China', 'Indonesia', 'Brazil']]
#print(df_pivot)

## Line Plot
df_pivot.plot(kind="line", xlabel="Year", ylabel="Population", title="Population of 1955-2020", figsize=(10, 5))
plt.savefig("population_line.png")
#plt.show()

## Bar Plot
df_pivot.plot(kind="bar", xlabel="Year", ylabel="Population", title="Population of 1955-2020", figsize=(10, 5))
plt.savefig("population_bar.png")
#plt.show()
### select for specific year(s)
df_pivot_2020 = df_pivot[df_pivot.index.isin([2020])]
### transpose the table to switch rows and columns
df_pivot_2020 = df_pivot_2020.T
df_pivot_2020.plot(kind="bar", color = "purple", xlabel="Country", ylabel="Population", title="Population of 2020", figsize=(10, 5))
plt.savefig("population_bar_2020.png")
#plt.show()
### Bar plot grouped by "n" variables
df_pivot_sample = df_pivot[df_pivot.index.isin([1980, 1990, 2000, 2010, 2020])]
#print(df_pivot_sample)
df_pivot_sample.plot(kind="bar", stacked=True, color = ["purple", "green", "orange", "blue", "red"], xlabel="Country", ylabel="Population", title="Population of 1980, 1990, 2000, 2010, 2020", figsize=(10, 5))
plt.savefig("population_bar_1980_1990_2000_2010_2020.png")
#plt.show()

## Pie Chart
df_pivot_2020 = df_pivot[df_pivot.index.isin([2020])].T # we transformed to make the country as row and year as column
df_pivot_2020.rename(columns={2020: '2020'}, inplace=True)
df_pivot_2020.plot(kind='pie', y='2020', autopct='%1.1f%%', figsize=(10, 5), title="Population of 2020")
#plt.show()
plt.savefig("population_pie_2020.png")

## Box Plot
### Single Box Plot
df_pivot_US = df_pivot['United States']
df_pivot_US.plot(kind="box", color="green", xlabel="Year", ylabel="Population", title="Population of United States")
plt.savefig("population_box_US.png")
#plt.show()
### Multiple Box Plot
df_pivot.plot(kind="box", color="green", xlabel="Year", ylabel="Population", title="Population of 1955-2020", figsize=(10, 5))
plt.savefig("population_box.png")
#plt.show()

## Histogram
df_pivot[['India', 'China']].plot(kind="hist", xlabel="Population", ylabel="Frequency", title="Population of United States")
plt.savefig("population_hist.png")
#plt.show()

## Scatter Plot
df_pop_scat = df_population[df_population['country'].isin(['United States', 'India', 'China', 'Indonesia', 'Brazil'])]
df_pop_scat.plot(kind="scatter", x="year", y="population", xlabel="Year", ylabel="Population", title="Population of United States", s=20, color="green", alpha=0.5)
plt.savefig("population_scatter.png")
#plt.show()

## export to excel sheet
df_pivot.to_excel("population_pivot.xlsx")