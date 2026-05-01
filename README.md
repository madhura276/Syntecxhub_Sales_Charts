# Syntecxhub Sales Charts

This project is created for the Syntecxhub Data Science Internship task.

## Project Topic

Project 1: Time Series & Category Charts

## Objective

The objective of this project is to analyze sales data using time series and category-based visualizations. The project includes sales trend analysis, monthly aggregation, category comparison, category share analysis, and a short written summary.

## Features

- Load sales data from CSV
- Plot sales over time using a line chart
- Aggregate sales monthly
- Compare sales by category using bar charts
- Show category-wise sales share using a pie chart
- Compare sales by region
- Save all charts as PNG files
- Export a short summary report

## Project Structure

```txt
Syntecxhub_Sales_Charts/
├── data/
│   └── sales_data.csv          # Sales dataset used for analysis
├── charts/
│   ├── sales_over_time.png     # Line chart showing sales trend over time
│   ├── monthly_sales.png       # Bar chart showing monthly sales aggregation
│   ├── category_sales.png      # Bar chart comparing sales by category
│   ├── category_share.png      # Pie chart showing category-wise sales share
│   └── region_sales.png        # Bar chart comparing sales by region
├── main.py                     # Main Python script for data analysis and chart generation
├── summary.txt                 # Short summary and interpretation of the charts
├── requirements.txt            # Python libraries required for the project
└── README.md                   # Project documentation
```

## Dataset Columns
The dataset contains the following columns:

- Date
- Category
- Sales
- Region

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

## How To Run

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the project:

```powershell
python main.py
```

After running the script, charts will be saved inside the charts/ folder and the summary will be saved in summary.txt.

## Output Charts

The project generates the following charts:

- Sales Over Time
- Monthly Sales Aggregation
- Sales by Category
- Category-wise Sales Share
- Sales by Region

## Summary

The analysis shows how sales change over time, which categories perform best, which month has the highest sales, and which region contributes the most. This helps understand business performance using simple and effective visualizations.

## Internship

This project was completed as part of the Syntecxhub Data Science Internship.


**6. Run The Project**

In terminal:

```bash
python main.py
```
You should see:

- Analysis completed successfully.
- Charts saved in the charts folder.
- Summary saved as summary.txt.

