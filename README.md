# Population Visualization Projects

This folder contains two related mini-projects that visualize global population trends for five countries (United States, India, China, Indonesia, Brazil) between 1955 and 2020.

## Repository Structure

```
Youtube/Visualization/
├── Data Visualization/
│   ├── data_visualization.py
│   ├── population_total.csv
│   └── *.png (static Matplotlib outputs)
└── Intractive Data Visualization using Plotly express/
    ├── plotly_express.py
    ├── population_total.csv
    └── *.png (exported Plotly figures)
```

### Data Visualization (Matplotlib)
* Uses `pandas` and `matplotlib` for static plots.
* Generates line, bar, stacked bar, pie, box, histogram, and scatter plots.
* Exports each chart to PNG and saves the pivot table to `population_pivot.xlsx`.

### Interactive Data Visualization using Plotly Express
* Uses `pandas`, `plotly.express`, and `kaleido` for richer, interactive-ready visuals.
* Creates the same family of charts plus grouped histograms and scatter plots.
* Exports all charts to PNG via Kaleido (no browser window required).

## Dataset
Both projects rely on the same CSV:

- `population_total.csv` — includes columns `year`, `country`, `population`.
- Rows with missing values are dropped before pivoting.
- Only five focus countries are selected for plotting.

## Requirements
Install dependencies in your Python environment (3.8+ recommended):

```bash
pip install pandas matplotlib plotly kaleido
```

> `kaleido` is needed for saving Plotly figures as static images.

## Running the Scripts
From the appropriate sub-folder:

```bash
python3 data_visualization.py
# or
python3 plotly_express.py
```

Outputs are written to PNG files in the same folder. Adjust any `fig.show()` or `plt.show()` calls if you want interactive windows while running locally.

## Customization Tips
- Update `df_pivot = ...[['United States', 'India', 'China', 'Indonesia', 'Brazil']]` to include more countries.
- Change the sampled years in the grouped bar chart (`[1980, 1990, 2000, 2010, 2020]`).
- Modify Plotly templates or color sequences to match presentation needs.

## Troubleshooting
- **Missing Kaleido**: Install or upgrade Kaleido if Plotly image export fails.
- **Encoding errors**: Ensure the CSV is UTF-8 encoded; re-save if necessary.
- **Different dataset path**: Update the `pd.read_csv(...)` path if the CSV lives elsewhere.

## Next Steps
- Experiment with Plotly animations (e.g., `px.choropleth` for global maps).
- Build dashboards in Dash or Streamlit using the processed data.
- Integrate other demographic indicators (birth rate, GDP, etc.) for multi-metric comparisons.
