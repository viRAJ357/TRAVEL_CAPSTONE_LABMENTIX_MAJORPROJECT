# analysis.py
"""Travel Capstone Data Analysis

This script performs an exploratory data analysis (EDA) on the extracted
travel_capstone dataset. It generates summary statistics, missing-value
reports, correlation heatmaps, and several visualizations saved as PNG
files in the `figures/` subdirectory. An HTML report (`report.html`) is
produced that embeds the generated images for easy review.

Dependencies: pandas, numpy, matplotlib, seaborn, plotly, jinja2
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from jinja2 import Environment, FileSystemLoader

# -------------------------------------------------------------------
# Helper functions
# -------------------------------------------------------------------

def load_data(data_dir: str) -> pd.DataFrame:
    """Load the first CSV/Excel file found in *data_dir*.
    The travel_capstone zip typically contains a single CSV file.
    """
    for f in os.listdir(data_dir):
        if f.lower().endswith(('.csv', '.xlsx', '.xls')):
            path = os.path.join(data_dir, f)
            if f.lower().endswith('.csv'):
                df = pd.read_csv(path)
            else:
                df = pd.read_excel(path)
            print(f"Loaded {f} with shape {df.shape}")
            return df
    raise FileNotFoundError("No CSV or Excel file found in the dataset folder.")

def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    miss = df.isnull().mean() * 100
    return miss[miss > 0].sort_values(ascending=False).to_frame('Missing%')

def correlation_heatmap(df: pd.DataFrame, out_path: str):
    corr = df.select_dtypes(include=[np.number]).corr()
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, cmap='coolwarm', annot=False, fmt='.2f')
    plt.title('Numeric Correlation Heatmap')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

def price_distribution(df: pd.DataFrame, out_path: str):
    plt.figure(figsize=(8, 5))
    sns.histplot(df['price'], bins=30, kde=True)
    plt.title('Price Distribution')
    plt.xlabel('Price')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

def top_destinations(df: pd.DataFrame, out_path: str, top_n: int = 10):
    if 'destination' not in df.columns:
        return
    top = df['destination'].value_counts().head(top_n)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=top.values, y=top.index, palette='viridis')
    plt.title(f'Top {top_n} Destinations')
    plt.xlabel('Number of Trips')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

def generate_html_report(context: dict, template_dir: str, out_path: str):
    env = Environment(loader=FileSystemLoader(template_dir))
    template = env.get_template('report_template.html')
    html = template.render(**context)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)

# -------------------------------------------------------------------
# Main execution
# -------------------------------------------------------------------
if __name__ == '__main__':
    DATA_ROOT = r"C:\Users\nikhi\OneDrive\Desktop\MAJOR PROJECTLABMENTIX\travel_capstone"
    FIG_DIR = os.path.join(DATA_ROOT, 'figures')
    os.makedirs(FIG_DIR, exist_ok=True)

    df = load_data(DATA_ROOT)

    # Summary stats
    summary = df.describe(include='all').to_dict()
    missing = missing_report(df).to_dict()

    # Visualizations
    corr_path = os.path.join(FIG_DIR, 'correlation_heatmap.png')
    correlation_heatmap(df, corr_path)

    price_path = os.path.join(FIG_DIR, 'price_distribution.png')
    price_distribution(df, price_path)

    dest_path = os.path.join(FIG_DIR, 'top_destinations.png')
    top_destinations(df, dest_path)

    # HTML report generation
    tmpl_dir = os.path.join(os.path.dirname(__file__), 'templates')
    os.makedirs(tmpl_dir, exist_ok=True)
    # Write a minimal Jinja2 template if not present
    tmpl_file = os.path.join(tmpl_dir, 'report_template.html')
    if not os.path.exists(tmpl_file):
        with open(tmpl_file, 'w', encoding='utf-8') as f:
            f.write('''<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Travel Capstone EDA Report</title></head>
<body>
<h1>Travel Capstone Exploratory Data Analysis</h1>
<h2>Summary Statistics</h2>
<pre>{{ summary|pprint }}</pre>
<h2>Missing Data (%)</h2>
<pre>{{ missing|pprint }}</pre>
<h2>Visualizations</h2>
<img src="figures/correlation_heatmap.png" alt="Correlation Heatmap" style="max-width:800px;">
<img src="figures/price_distribution.png" alt="Price Distribution" style="max-width:800px;">
<img src="figures/top_destinations.png" alt="Top Destinations" style="max-width:800px;">
</body>
</html>''')
    report_path = os.path.join(DATA_ROOT, 'report.html')
    generate_html_report({
        'summary': summary,
        'missing': missing,
        'fig_dir': 'figures'
    }, tmpl_dir, report_path)

    print(f"Report generated at {report_path}")
