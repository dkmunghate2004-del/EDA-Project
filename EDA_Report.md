# Exploratory Data Analysis Report: Student Performance

## 1. Introduction
Exploratory Data Analysis (EDA) summarises a dataset with statistics and graphs to find patterns before any modelling. This report studies the Mathematics grades of secondary school students from two Portuguese schools.

## 2. Problem Statement
Which personal, family and study-related factors are associated with a student's final Mathematics grade, and how strongly do earlier grades relate to it?

## 3. Dataset Description
- Source: UCI Machine Learning Repository, *Student Performance* (Cortez, 2008), Mathematics file `student-mat.csv`.
- Size: 395 students, 33 columns. School year 2005-2006, collected from school reports and questionnaires.
- Groups of variables: demographic (`sex`, `age`, `address`), family (`Medu`, `Fedu`, `famsize`), study (`studytime`, `failures`, `absences`), lifestyle (`goout`, `Dalc`, `Walc`) and grades `G1`, `G2`, `G3` (0 to 20). `G3` is the final grade.

## 4. Data Preprocessing
| Step | Action | Result |
|---|---|---|
| 1 | Stripped extra spaces from text values | Text standardised |
| 2 | Confirmed numeric columns are numeric | G1, G2 usable as numbers |
| 3 | Checked age, study time, absences and grades against documented ranges | 0 invalid values |
| 4 | Checked missing values (median/mode filling is coded if needed) | 0 missing |
| 5 | Checked duplicate rows | 0 duplicates |
| 6 | Converted 17 text columns to the category type | Done |
| 7 | Reviewed zero final grades | 38 found and kept |

The dataset was already clean, so no values were changed to create artificial problems. A zero in `G3` may mean the student did not take the final exam, but the dataset does not say so. These rows are therefore kept, and their effect is reported separately.

## 5. Exploratory Data Analysis and Statistical Summaries
| Variable | Mean | Median | Mode | Min | Max | Std. dev. | Variance |
|---|---|---|---|---|---|---|---|
| age | 16.70 | 17 | 16 | 15 | 22 | 1.28 | 1.63 |
| studytime (1-4) | 2.04 | 2 | 2 | 1 | 4 | 0.84 | 0.70 |
| failures | 0.33 | 0 | 0 | 0 | 3 | 0.74 | 0.55 |
| absences | 5.71 | 4 | 0 | 0 | 75 | 8.00 | 64.05 |
| G1 | 10.91 | 11 | 10 | 3 | 19 | 3.32 | 11.02 |
| G2 | 10.71 | 11 | 9 | 0 | 19 | 3.76 | 14.15 |
| G3 | 10.42 | 11 | 10 | 0 | 20 | 4.58 | 20.99 |

The console output of `src/eda_analysis.py` gives these measures for all 16 numerical variables. The overall pass rate (`G3` of 10 or more) is **67.1%**.

## 6. Graphical Visualizations

### 6.1 Bar chart
![Bar chart](../visualizations/bar_chart.png)

Mean final grade is 10.05 (under 2 hours), 10.17 (2 to 5), 11.40 (5 to 10) and 11.26 (over 10). Students studying 5 hours or more score about one mark higher, but the increase is not steady.

### 6.2 Histogram
![Histogram](../visualizations/histogram.png)

Most grades fall between 8 and 15. There is a separate group of 38 zeros, which pulls the mean (10.42) below the median (11).

### 6.3 Pie chart
![Pie chart](../visualizations/pie_chart.png)

About half of the students (50.1%) study 2 to 5 hours a week, 26.6% study under 2 hours, and only 6.8% study over 10 hours.

### 6.4 Box plot
![Box plot](../visualizations/box_plot.png)

Median grade falls from 11 (no past failures) to 9, 8 and 7 (one, two and three failures). The groups with two and three failures are small (17 and 16 students).

### 6.5 Scatter plot
![Scatter plot](../visualizations/scatter_plot.png)

`G2` and `G3` have a strong, nearly straight-line relationship. The exceptions are the zero final grades.

### 6.6 Correlation heatmap
![Correlation heatmap](../visualizations/correlation_heatmap.png)

The strongest block is `G1`, `G2`, `G3`. Other clear links are `Medu` with `Fedu` (0.62) and `Dalc` with `Walc` (0.65).

## 7. Correlation Analysis
| Variable | Pearson r with G3 |
|---|---|
| G2 | 0.905 |
| G1 | 0.801 |
| failures | -0.360 |
| Medu | 0.217 |
| age | -0.162 |
| Fedu | 0.152 |
| goout | -0.133 |
| traveltime | -0.117 |
| studytime | 0.098 |
| absences | 0.034 |

**Effect of zero grades.** Across all students, `absences` has almost no correlation with `G3` (0.034). Among the 357 students with a grade above zero it is -0.213. In the same subset, `failures` changes from -0.360 to -0.294 and `G2` rises to 0.966. A single correlation value can therefore hide a pattern, and unusual records should always be checked.

## 8. Important Observations
| Group | Mean G3 | Students |
|---|---|---|
| Wants higher education: yes / no | 10.61 / 6.80 | 375 / 20 |
| Male / female | 10.91 / 9.97 | 187 / 208 |
| Urban / rural | 10.67 / 9.51 | 307 / 88 |
| Internet at home: yes / no | 10.62 / 9.41 | 329 / 66 |
| In a romantic relationship: no / yes | 10.84 / 9.58 | 263 / 132 |
| Extra school support: no / yes | 10.56 / 9.43 | 344 / 51 |

Extra school support is probably given to students who are already struggling, so the lower mean does not show that support is harmful. This is an interpretation that the data alone cannot confirm.

## 9. Key Findings
1. Earlier grades are by far the strongest indicators of the final grade.
2. Past failures are the strongest non-grade factor.
3. Mother's education has a weak positive association.
4. Study time has only a weak association (r = 0.098).
5. Zero final grades strongly affect some correlations, especially for absences.

## 10. Conclusion
Final Mathematics performance is closely tied to earlier performance. Schools could use first and second period grades and past failures as early warning signs and offer help before the final exam.

**Limitations:** the data covers only two schools in one year, several answers are self-reported, some groups are small, no statistical significance tests were run, and correlation does not prove causation. The findings may not apply to other countries, including India, or to present-day students.

## References
- Cortez, P. (2008). Student Performance [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T (CC BY 4.0)
- Cortez, P. and Silva, A. M. G. (2008). Using data mining to predict secondary school student performance.
