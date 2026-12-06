# Python Assignments – FPL19, FPL20 and FPL22

This repository contains three complete Python assignments suitable for a B.Tech first-semester submission.

## Folder structure

- `FPL19_NumPy_Array_Analyzer/` – NumPy statistics, slicing and vectorized addition.
- `FPL20_Pandas_Filtering_Sorting/` – Pandas DataFrame filtering and sorting.
- `FPL22_Sales_Visualization/` – Matplotlib line chart and Seaborn bar chart.

Each assignment folder contains:
- `solution.py` – complete program
- `sample1_input.txt` to `sample3_input.txt` – sample inputs
- `sample1_output.txt` to `sample3_output.txt` – corresponding expected outputs

The FPL22 folder also contains:
- `sales_line.png`
- `sales_bar.png`

## Requirements

Install the required libraries:

```bash
pip install numpy pandas matplotlib seaborn
```

## How to run

Run the required assignment from its folder, for example:

```bash
python solution.py
```

Then enter the input in the format shown in the sample input files.

## Sample coverage

### FPL19 – NumPy Array Analyzer
1. Positive integers
2. Negative numbers and zero
3. A sequence of positive integers

### FPL20 – Pandas Filtering and Sorting
1. Eligible and ineligible students
2. No eligible students
3. Tied marks; names are sorted alphabetically

### FPL22 – Sales Visualization
1. Four monthly sales values
2. Decimal sales values
3. Tied highest sales values; the first label is selected

**The submitted `sales_line.png` and `sales_bar.png` charts were generated using FPL22 Sample 1** (`FPL22_Sales_Visualization/sample1_input.txt`).

## Output conventions

- FPL19 prints the mean to two decimal places.
- FPL20 prints eligible records in descending marks order, then alphabetical name order for tied marks.
- FPL22 prints total sales to two decimal places and selects the first record when the maximum sales value is tied.
