# analysis.py
"""Travel Capstone Data Analysis

This script performs an exploratory data analysis (EDA) on the extracted
travel_capstone dataset (flights, hotels, users). It generates summary statistics, missing-value
reports, correlation heatmaps, and several visualizations saved as PNG
files in the `figures/` subdirectory. An HTML report (`report.html`) is
produced that embeds the generated images for easy review.

Dependencies: pandas, numpy, matplotlib, seaborn, jinja2
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from jinja2 import Environment, FileSystemLoader
import warnings
warnings.filterwarnings('ignore')

# -------------------------------------------------------------------
# Helper functions
# -------------------------------------------------------------------

def load_data(data_dir: str):
    """Load the flights, hotels, and users datasets from data_dir."""
    try:
        flights = pd.read_csv(os.path.join(data_dir, 'travel_capstone dataset', 'flights.csv'))
        hotels = pd.read_csv(os.path.join(data_dir, 'travel_capstone dataset', 'hotels.csv'))
        users = pd.read_csv(os.path.join(data_dir, 'travel_capstone dataset', 'users.csv'))
        print(f"Loaded flights with shape {flights.shape}")
        print(f"Loaded hotels with shape {hotels.shape}")
        print(f"Loaded users with shape {users.shape}")
        return flights, hotels, users
    except Exception as e:
        print("Error loading datasets:", e)
        raise FileNotFoundError("Could not find the dataset files in 'travel_capstone dataset' folder.")

def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    miss = df.isnull().mean() * 100
    return miss[miss > 0].sort_values(ascending=False).to_frame('Missing%')

def price_distribution(flights: pd.DataFrame, out_path: str):
    plt.figure(figsize=(10, 6))
    sns.histplot(flights['price'], bins=40, kde=True, color='purple')
    plt.title('Flight Price Distribution', fontsize=16)
    plt.xlabel('Price ($)')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

def flight_type_boxplot(flights: pd.DataFrame, out_path: str):
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='flightType', y='price', data=flights, palette='Set2')
    plt.title('Flight Price by Flight Type', fontsize=16)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()

def top_hotel_destinations(hotels: pd.DataFrame, out_path: str, top_n: int = 10):
    top = hotels['place'].value_counts().head(top_n)
    plt.figure(figsize=(12, 6))
    sns.barplot(x=top.values, y=top.index, palette='viridis')
    plt.title(f'Top {top_n} Hotel Destinations', fontsize=16)
    plt.xlabel('Number of Bookings')
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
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
    DATA_ROOT = os.path.join(os.path.dirname(__file__), 'travel_capstone')
    FIG_DIR = os.path.join(DATA_ROOT, 'figures')
    os.makedirs(FIG_DIR, exist_ok=True)

    flights, hotels, users = load_data(DATA_ROOT)

    # Summary stats
    summary_flights = flights.describe().to_dict()
    missing = missing_report(flights).to_dict()

    # Visualizations
    dist_path = os.path.join(FIG_DIR, 'price_distribution.png')
    price_distribution(flights, dist_path)

    ftype_path = os.path.join(FIG_DIR, 'flight_type_boxplot.png')
    flight_type_boxplot(flights, ftype_path)

    dest_path = os.path.join(FIG_DIR, 'top_destinations.png')
    top_hotel_destinations(hotels, dest_path)

    # HTML report generation
    tmpl_dir = os.path.join(os.path.dirname(__file__), 'templates')
    os.makedirs(tmpl_dir, exist_ok=True)
    
    # Write a better Jinja2 template
    tmpl_file = os.path.join(tmpl_dir, 'report_template.html')
    with open(tmpl_file, 'w', encoding='utf-8') as f:
        f.write('''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Travel Capstone EDA Report</title>
    <style>
        body { font-family: 'Inter', sans-serif; background-color: #f4f7f6; color: #333; margin: 0; padding: 0; }
        .container { max-width: 1000px; margin: 40px auto; padding: 30px; background: #fff; box-shadow: 0 10px 30px rgba(0,0,0,0.1); border-radius: 12px; }
        h1 { text-align: center; color: #2c3e50; }
        h2 { color: #34495e; border-bottom: 2px solid #ecf0f1; padding-bottom: 10px; margin-top: 40px; }
        .img-container { text-align: center; margin-top: 20px; }
        img { max-width: 100%; border-radius: 8px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); margin-bottom: 20px; }
        pre { background: #ecf0f1; padding: 15px; border-radius: 6px; overflow-x: auto; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Travel Capstone Exploratory Data Analysis</h1>
        
        <h2>Summary Statistics (Flights)</h2>
        <pre>{{ summary|pprint }}</pre>
        
        <h2>Missing Data (%)</h2>
        <pre>{{ missing|pprint }}</pre>
        
        <h2>Data Visualizations</h2>
        <div class="img-container">
            <img src="figures/price_distribution.png" alt="Price Distribution">
            <img src="figures/flight_type_boxplot.png" alt="Flight Type vs Price">
            <img src="figures/top_destinations.png" alt="Top Destinations">
        </div>
    </div>
</body>
</html>''')

    report_path = os.path.join(DATA_ROOT, 'report.html')
    generate_html_report({
        'summary': summary_flights,
        'missing': missing,
        'fig_dir': 'figures'
    }, tmpl_dir, report_path)

    print(f"Report generated at {report_path}")
