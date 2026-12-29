# Exploratory Data Analysis: Student Performance

## Project Overview
An EDA of 395 secondary school students' Mathematics grades, using Python 3.5 and Spyder.

## Objectives
- Load, understand and clean a real dataset.
- Calculate descriptive statistics and correlations.
- Visualize patterns with six graphs.
- Identify the factors associated with the final grade.

## Dataset Description
`dataset/dataset.csv` is the Mathematics file (`student-mat.csv`) of the UCI Student Performance dataset: 395 rows, 33 columns, semicolon separated. It describes students' background, habits and grades (`G1`, `G2`, final grade `G3`, each 0 to 20).

## Technologies Used
Python 3.5, Spyder, Windows, Git and GitHub.

## Python Libraries
NumPy 1.18.5, Pandas 0.25.3, Matplotlib 3.0.3, Seaborn 0.9.1, SciPy 1.4.1.

## Folder Structure
```
EDA-Project/
├── dataset/dataset.csv
├── visualizations/        (six PNG graphs)
├── src/eda_analysis.py
├── reports/EDA_Report.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation (Windows)
Python 3.5 is no longer supported, so keep it in a separate environment. With Anaconda Prompt, from the project folder:
```
conda create -n eda35 python=3.5 pip
conda activate eda35
pip install -r requirements.txt
```
If your college computer already has Python 3.5 with these libraries, you can use it directly.

## How to Run in Spyder
1. Point Spyder to the environment: **Tools > Preferences > Python interpreter**, then choose the `eda35` `python.exe`. Install a compatible kernel first if Spyder asks for `spyder-kernels` (use the version it names).
2. Open `src/eda_analysis.py`.
3. Press **F5**. Results appear in the console and graphs are saved in `visualizations/`.

From a terminal: `python src/eda_analysis.py`

## Analysis and Visualization Results
| Bar chart | Histogram |
|---|---|
| ![Bar](visualizations/bar_chart.png) | ![Histogram](visualizations/histogram.png) |

| Pie chart | Box plot |
|---|---|
| ![Pie](visualizations/pie_chart.png) | ![Box](visualizations/box_plot.png) |

| Scatter plot | Correlation heatmap |
|---|---|
| ![Scatter](visualizations/scatter_plot.png) | ![Heatmap](visualizations/correlation_heatmap.png) |

Full discussion: [EDA Report](reports/EDA_Report.md)

## Key Findings
- Pass rate is 67.1%; mean final grade is 10.42 and median is 11.
- `G2` (r = 0.905) and `G1` (r = 0.801) are most strongly related to `G3`.
- Past failures are the strongest non-grade factor (r = -0.360).
- Study time has only a weak link (r = 0.098).
- 38 zero final grades hide the negative link with absences (0.034 with them, -0.213 without).

## Conclusion
Earlier grades and past failures can help schools identify students who need support. These are associations, not proof of cause.

## Dataset Source and Credits
Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T

Dataset page: https://archive.ics.uci.edu/dataset/320

Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The CSV was obtained from a public GitHub mirror and is redistributed unmodified with attribution.
