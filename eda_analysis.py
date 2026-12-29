from __future__ import print_function

import os
import sys

try:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
except ImportError as error:
    sys.exit("Missing library: {0}. Run: pip install -r requirements.txt".format(error))

# 1. Settings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "dataset", "dataset.csv")
PLOT_DIR = os.path.join(BASE_DIR, "visualizations")
PASS_MARK = 10  # Grades are out of 20; 10 or more is a pass
STUDY_LABELS = ["< 2 hours", "2 to 5 hours", "5 to 10 hours", "> 10 hours"]
EXPECTED_COLUMNS = ["school", "sex", "age", "studytime", "failures",
                    "absences", "goout", "Medu", "G1", "G2", "G3"]


def heading(title):
    """Print a section heading in the console."""
    print("\n" + "=" * 70 + "\n" + title + "\n" + "=" * 70)

# 2. Loading and understanding

def load_data(path):
    """Read the semicolon-separated CSV file and check it is usable."""
    try:
        data = pd.read_csv(path, sep=";")
    except (IOError, OSError):
        sys.exit("Dataset not found: {0}".format(path))
    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        sys.exit("Could not read the dataset: {0}".format(error))
    missing = [name for name in EXPECTED_COLUMNS if name not in data.columns]
    if missing:
        sys.exit("Dataset is missing columns: {0}".format(", ".join(missing)))
    return data


def describe_data(data):
    """Display records, shape, types, missing values and duplicates."""
    heading("DATA UNDERSTANDING")
    print("First five records:\n", data.head())
    print("\nLast five records:\n", data.tail())
    print("\nRows: {0}, Columns: {1}".format(data.shape[0], data.shape[1]))
    print("\nColumn data types:\n", data.dtypes)
    print("\nMissing values per column:\n", data.isnull().sum())
    print("\nDuplicate records:", data.duplicated().sum())

# 3. Cleaning

def clean_data(raw):
    """Return a cleaned copy of the data and report each step."""
    heading("DATA CLEANING")
    data = raw.copy()

    # Step 1: remove stray spaces from text values
    text_columns = list(data.select_dtypes(include=["object"]).columns)
    for name in text_columns:
        data[name] = data[name].str.strip()

    # Step 2: make sure number columns really are numbers
    number_columns = [c for c in data.columns if c not in text_columns]
    number_columns += [c for c in ["G1", "G2", "G3"] if c in text_columns]
    for name in number_columns:
        data[name] = pd.to_numeric(data[name], errors="coerce")
    text_columns = [c for c in text_columns if c not in number_columns]

    # Step 3: mark values outside the documented range as missing
    ranges = {"age": (15, 22), "absences": (0, 93), "G1": (0, 20),
              "G2": (0, 20), "G3": (0, 20), "studytime": (1, 4)}
    for name, (low, high) in ranges.items():
        invalid = data[name].notnull() & ~data[name].between(low, high)
        print("Out-of-range values in {0}: {1}".format(name, invalid.sum()))
        data.loc[invalid, name] = np.nan

    # Step 4: fill any missing values (median for numbers, mode for text)
    print("Missing values to fill:", int(data.isnull().sum().sum()))
    for name in data.columns:
        if data[name].isnull().any():
            if name in text_columns:
                data[name] = data[name].fillna(data[name].mode()[0])
            else:
                data[name] = data[name].fillna(data[name].median())

    # Step 5: remove exact duplicate rows
    before = len(data)
    data = data.drop_duplicates().reset_index(drop=True)
    print("Duplicate rows removed:", before - len(data))

    # Step 6: store text columns as categories
    for name in text_columns:
        data[name] = data[name].astype("category")
    print("Text columns converted to category:", len(text_columns))

    # Step 7: report (but keep) zero final grades
    print("Students with a final grade of 0 (kept):", (data["G3"] == 0).sum())
    return data

# 4. Statistics, patterns and correlation

def statistical_analysis(data):
    """Display descriptive statistics and return the correlation matrix."""
    heading("STATISTICAL ANALYSIS")
    numbers = data.select_dtypes(include=[np.number])
    summary = pd.DataFrame({
        "mean": numbers.mean(), "median": numbers.median(),
        "mode": numbers.mode().iloc[0],  # first mode if there are several
        "min": numbers.min(), "max": numbers.max(),
        "std": numbers.std(), "variance": numbers.var()},
        columns=["mean", "median", "mode", "min", "max", "std", "variance"])
    print(summary.round(2).to_string())
    correlation = numbers.corr()
    print("\nCorrelation matrix (Pearson):\n", correlation.round(2).to_string())
    return correlation


def pattern_analysis(data, correlation):
    """Display the factors most related to the final grade."""
    heading("PATTERNS AND INFLUENCING FACTORS")
    ranked = correlation["G3"].drop("G3")
    ranked = ranked.reindex(ranked.abs().sort_values(ascending=False).index)
    print("Correlation with final grade (G3):\n", ranked.round(3).to_string())

    for name in ["failures", "studytime", "higher", "sex", "school",
                 "address", "internet", "schoolsup", "romantic",
                 "Medu", "goout"]:
        table = data.groupby(name)["G3"].agg(["count", "mean", "median"])
        print("\nFinal grade by {0}:\n".format(name), table.round(2))

    print("\nOverall pass rate: {0:.1f}%".format(
        (data["G3"] >= PASS_MARK).mean() * 100))
    scored = data[data["G3"] > 0]
    print("\nWithout zero final grades ({0} students):".format(len(scored)))
    for name in ["absences", "failures", "G1", "G2"]:
        print("  corr({0}, G3) = {1:.3f}".format(
            name, scored[name].corr(scored["G3"])))

# 5. Visualizations

def save_plot(figure, filename):
    """Save a figure inside the visualizations folder."""
    figure.tight_layout()
    try:
        figure.savefig(os.path.join(PLOT_DIR, filename), dpi=150)
        print("Saved", filename)
    except (IOError, OSError) as error:
        print("Could not save {0}: {1}".format(filename, error))


def create_plots(data, correlation):
    """Create and save all six graphs."""
    heading("VISUALIZATIONS")
    if not os.path.isdir(PLOT_DIR):
        os.makedirs(PLOT_DIR)
    sns.set(style="whitegrid")

    # Bar chart
    means = data.groupby("studytime")["G3"].mean().reindex([1, 2, 3, 4])
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.bar(STUDY_LABELS, means.values, color="steelblue")
    axis.axhline(data["G3"].mean(), color="red", linestyle="--",
                 label="Overall mean")
    for position, value in enumerate(means.values):
        axis.text(position, value - 0.8, "{0:.2f}".format(value), ha="center",
                  color="white", fontweight="bold")
    axis.set(title="Average Final Grade by Weekly Study Time",
             xlabel="Weekly study time", ylabel="Mean final grade (0-20)",
             ylim=(0, 15))
    axis.legend()
    save_plot(figure, "bar_chart.png")

    # Histogram
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.hist(data["G3"].values, bins=np.arange(-0.5, 21.5, 1), color="seagreen",
              edgecolor="white")
    axis.axvline(data["G3"].mean(), color="red", linestyle="--", label="Mean")
    axis.axvline(data["G3"].median(), color="black", label="Median")
    axis.set(title="Distribution of Final Grades", xlabel="Final grade (G3)",
             ylabel="Number of students")
    axis.legend()
    save_plot(figure, "histogram.png")

    # Pie chart (a pie chart has no axes, so the legend explains the slices)
    counts = data["studytime"].value_counts().reindex([1, 2, 3, 4])
    figure, axis = plt.subplots(figsize=(8, 5))
    wedges = axis.pie(counts.values, autopct="%1.1f%%", startangle=90,
                      colors=sns.color_palette("pastel", 4))[0]
    axis.legend(wedges, STUDY_LABELS, title="Study time per week",
                loc="center left", bbox_to_anchor=(0.95, 0.5))
    axis.set_title("Share of Students by Weekly Study Time")
    axis.axis("equal")
    save_plot(figure, "pie_chart.png")

    # Box plot
    figure, axis = plt.subplots(figsize=(8, 5))
    sns.boxplot(x="failures", y="G3", data=data, ax=axis, color="skyblue")
    axis.set(title="Final Grade by Number of Past Class Failures",
             xlabel="Past failures", ylabel="Final grade (0-20)")
    save_plot(figure, "box_plot.png")

    # Scatter plot
    figure, axis = plt.subplots(figsize=(8, 5))
    zero = data["G3"] == 0
    for mask, colour, label in [(~zero, "steelblue", "Final grade above 0"),
                                (zero, "crimson", "Final grade of 0")]:
        axis.scatter(data.loc[mask, "G2"], data.loc[mask, "G3"],
                     c=colour, alpha=0.6, label=label)
    axis.set(title="Second Period Grade vs Final Grade",
             xlabel="Second period grade (G2)", ylabel="Final grade (G3)")
    axis.legend()
    save_plot(figure, "scatter_plot.png")

    # Correlation heatmap (the colour bar acts as its legend)
    figure, axis = plt.subplots(figsize=(12, 10))
    sns.heatmap(correlation, annot=True, fmt=".2f", cmap="coolwarm",
                vmin=-1, vmax=1, square=True, ax=axis,
                annot_kws={"size": 8},
                cbar_kws={"label": "Pearson correlation"})
    axis.set(title="Correlation Heatmap of Numerical Variables",
             xlabel="Variables", ylabel="Variables")
    save_plot(figure, "correlation_heatmap.png")

# 6. Main program

def main():
    """Run the complete analysis."""
    pd.set_option("display.width", 120)
    pd.set_option("display.max_columns", 40)
    raw = load_data(DATA_PATH)
    describe_data(raw)
    data = clean_data(raw)
    correlation = statistical_analysis(data)
    pattern_analysis(data, correlation)
    create_plots(data, correlation)
    heading("ANALYSIS COMPLETE")
    plt.show()


if __name__ == "__main__":
    main()
