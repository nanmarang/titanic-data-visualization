# Project 02 — Data Visualization with Matplotlib & Seaborn

An end-to-end exploratory data visualization project on the Seaborn `tips` dataset (`n = 244` restaurant meals), designed around clear questions, honest axes, colorblind-safe palettes, finding-oriented titles, and one-line takeaways under every chart.

---

## Project Structure

```text
project-02-data-visualization/
├── data/
│   └── tips.csv                                  # Local copy of sns.load_dataset("tips")
├── outputs/
│   ├── tips_dashboard.png                        # 2x2 combined dashboard (150 dpi)
│   ├── 01_bill_distribution_histogram.png        # Q1: Histogram of total bills
│   ├── 02_tips_by_day_boxplot.png                # Q2: Box plot of tips by day
│   ├── 03_avg_bill_by_day_time_barchart.png      # Q3: Grouped bar chart (zero-anchored)
│   ├── 04_bill_vs_tip_scatterplot.png            # Q4: Scatter plot + trend line by meal time
│   └── 05_correlation_heatmap.png                # Q5: Annotated numeric correlation matrix
├── tips_visualization.ipynb                      # Executed Jupyter Notebook with inline charts & takeaways
├── tips_visualization.py                         # Clean Python script regenerating all charts
└── README.md                                     # Questions, visuals, takeaways, and checklist
```

---

## How to Run

```bash
pip install pandas numpy matplotlib seaborn
python tips_visualization.py
```

Or open [tips_visualization.ipynb](tips_visualization.ipynb) in JupyterLab, VS Code, or Google Colab.

---

## Questions, Charts & Written Takeaways

### Combined Dashboard (2x2 Grid, 150 dpi)

![Restaurant Tips 2x2 Dashboard](outputs/tips_dashboard.png)

**Takeaway:** Most restaurant bills sit under \$25 (median \$17.80), Sunday brings the highest median tip (\$3.15), larger bills strongly drive higher tips across meal times, and `total_bill` and `tip` have the strongest numeric correlation (`r = 0.68`).

---

### 1. How are restaurant bills distributed across meals? (Histogram)

![Histogram of Total Bills](outputs/01_bill_distribution_histogram.png)

**Takeaway:** Restaurant bills are right-skewed with 77.5% of meals under \$25, a median of \$17.80, and an interquartile range from \$13.35 to \$24.13.

---

### 2. Do tip amounts differ across days of the week? (Box Plot)

![Box Plot of Tips by Day](outputs/02_tips_by_day_boxplot.png)

**Takeaway:** Sunday meals earn the highest median tip (\$3.15) compared with Thursday (\$2.30) and Saturday (\$2.75), while Saturday exhibits the widest spread and highest outlier tips up to \$10.00.

---

### 3. How does average total bill compare by day and meal time? (Bar Chart)

![Grouped Bar Chart of Average Total Bill by Day and Meal Time](outputs/03_avg_bill_by_day_time_barchart.png)

**Takeaway:** Weekend dinners generate the highest average bills (\$21.41 on Sunday and \$20.44 on Saturday), whereas Friday lunch records the lowest average bill (\$12.85).

---

### 4. Does a larger total bill lead to a larger tip, and does meal time matter? (Scatter Plot)

![Scatter Plot of Total Bill vs Tip by Meal Time](outputs/04_bill_vs_tip_scatterplot.png)

**Takeaway:** Bigger bills consistently lead to bigger tips for both Lunch and Dinner, with Dinner accounting for nearly all high-bill (\$30+) tables.

---

### 5. Which numeric variables move together most strongly? (Correlation Heatmap)

![Correlation Heatmap of Numeric Variables](outputs/05_correlation_heatmap.png)

**Takeaway:** Total bill and tip share the strongest numeric correlation (`r = 0.68`), followed by total bill and party size (`r = 0.60`), while tip and party size are moderately correlated (`r = 0.49`).

---

## Submission Checklist Verification

- **Each chart type fits its question:** Histogram for single-variable distribution, box plot for group spread/medians, zero-anchored bar chart for group averages, scatter plot for two-variable relationship, and heatmap for numeric correlations.
- **Title, labelled axes, and units:** Every chart states its finding in the title and labels axes clearly with `(USD)` units and formatted dollar ticks.
- **Consistent and colorblind-friendly colours:** Uses an Okabe-Ito-inspired blue/orange/purple palette (`#0072B2`, `#E69F00`, `#56B4E9`, `#CC79A7`) and sequential `"Blues"` colormap, avoiding red-green combinations.
- **Heatmap annotated and explained:** Pearson correlation coefficients are annotated to two decimal places and the strongest relationship (`total_bill` & `tip`, `r = 0.68`) is explicitly identified.
- **Takeaway sentence under every chart:** Present beneath every chart in both `README.md` and `tips_visualization.ipynb`.
- **Clear and honest at normal size:** Saved at 150 dpi with `plt.tight_layout()`, zero baselines preserved on bar charts, and sensible axis limits throughout.
