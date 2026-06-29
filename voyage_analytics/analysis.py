"""
analysis.py – EDA visualizations for Voyage Analytics MLOps project.
"""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

FIG_DIR = os.path.join(os.path.dirname(__file__), '..', 'travel_capstone', 'figures')
os.makedirs(FIG_DIR, exist_ok=True)

sns.set_theme(style='darkgrid', palette='muted')
plt.rcParams['figure.facecolor'] = '#0f172a'
plt.rcParams['axes.facecolor'] = '#1e293b'
plt.rcParams['text.color'] = 'white'
plt.rcParams['axes.labelcolor'] = 'white'
plt.rcParams['xtick.color'] = 'white'
plt.rcParams['ytick.color'] = 'white'
plt.rcParams['axes.titlecolor'] = 'white'


def plot_price_distribution(flights: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_facecolor('#1e293b')
    fig.set_facecolor('#0f172a')
    sns.histplot(flights['price'], bins=50, kde=True, color='#818cf8', ax=ax)
    ax.set_title('Flight Price Distribution', fontsize=18, fontweight='bold', color='white')
    ax.set_xlabel('Price ($)', color='white')
    ax.set_ylabel('Count', color='white')
    plt.tight_layout()
    path = os.path.join(FIG_DIR, 'price_distribution.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"[EDA] Saved: {path}")
    return path


def plot_flight_type_comparison(flights: pd.DataFrame):
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.set_facecolor('#0f172a')
    colors = ['#818cf8', '#f472b6', '#34d399']

    # Count
    counts = flights['flightType'].value_counts()
    axes[0].set_facecolor('#1e293b')
    axes[0].bar(counts.index, counts.values, color=colors)
    axes[0].set_title('Bookings by Flight Type', color='white', fontsize=14, fontweight='bold')
    axes[0].tick_params(colors='white')

    # Price boxplot
    axes[1].set_facecolor('#1e293b')
    data_by_type = [flights[flights['flightType'] == t]['price'].values for t in counts.index]
    bp = axes[1].boxplot(data_by_type, tick_labels=counts.index, patch_artist=True,
                         medianprops={'color': 'white', 'linewidth': 2})
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    axes[1].set_title('Price by Flight Type', color='white', fontsize=14, fontweight='bold')
    axes[1].tick_params(colors='white')

    plt.tight_layout()
    path = os.path.join(FIG_DIR, 'flight_type_comparison.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"[EDA] Saved: {path}")
    return path


def plot_top_destinations(hotels: pd.DataFrame):
    top = hotels['place'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(12, 7))
    fig.set_facecolor('#0f172a')
    ax.set_facecolor('#1e293b')
    bars = ax.barh(top.index[::-1], top.values[::-1],
                   color=plt.cm.plasma(np.linspace(0.2, 0.9, len(top))))
    ax.set_title('Top 10 Hotel Destinations', fontsize=18, fontweight='bold', color='white')
    ax.set_xlabel('Number of Bookings', color='white')
    ax.tick_params(colors='white')
    plt.tight_layout()
    path = os.path.join(FIG_DIR, 'top_destinations.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"[EDA] Saved: {path}")
    return path


def plot_agency_share(flights: pd.DataFrame):
    agency_counts = flights['agency'].value_counts()
    fig, ax = plt.subplots(figsize=(8, 8))
    fig.set_facecolor('#0f172a')
    ax.set_facecolor('#0f172a')
    colors = ['#818cf8', '#f472b6', '#34d399']
    wedges, texts, autotexts = ax.pie(
        agency_counts.values, labels=agency_counts.index,
        autopct='%1.1f%%', colors=colors, startangle=140,
        textprops={'color': 'white', 'fontsize': 13}
    )
    for at in autotexts:
        at.set_color('white')
    ax.set_title('Flight Bookings by Agency', fontsize=18, fontweight='bold', color='white')
    plt.tight_layout()
    path = os.path.join(FIG_DIR, 'agency_share.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"[EDA] Saved: {path}")
    return path


def plot_price_over_time(flights: pd.DataFrame):
    df = flights.copy()
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    monthly = df.groupby(df['date'].dt.to_period('M'))['price'].mean()
    monthly.index = monthly.index.astype(str)
    fig, ax = plt.subplots(figsize=(14, 6))
    fig.set_facecolor('#0f172a')
    ax.set_facecolor('#1e293b')
    ax.plot(monthly.index, monthly.values, color='#818cf8', linewidth=2.5, marker='o', markersize=4)
    ax.fill_between(monthly.index, monthly.values, alpha=0.2, color='#818cf8')
    ax.set_title('Average Flight Price Over Time', fontsize=18, fontweight='bold', color='white')
    ax.set_xlabel('Month', color='white')
    ax.set_ylabel('Avg Price ($)', color='white')
    plt.xticks(rotation=45, color='white', fontsize=8)
    ax.tick_params(colors='white')
    plt.tight_layout()
    path = os.path.join(FIG_DIR, 'price_over_time.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"[EDA] Saved: {path}")
    return path


def plot_user_demographics(users: pd.DataFrame):
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.set_facecolor('#0f172a')

    # Age distribution
    axes[0].set_facecolor('#1e293b')
    axes[0].hist(users['age'], bins=20, color='#34d399', edgecolor='#0f172a', linewidth=0.5)
    axes[0].set_title('User Age Distribution', color='white', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Age', color='white')
    axes[0].tick_params(colors='white')

    # Gender split
    axes[1].set_facecolor('#0f172a')
    g_counts = users['gender'].value_counts()
    axes[1].pie(g_counts.values, labels=g_counts.index, autopct='%1.1f%%',
                colors=['#818cf8', '#f472b6'], textprops={'color': 'white', 'fontsize': 13})
    axes[1].set_title('User Gender Split', color='white', fontsize=14, fontweight='bold')

    plt.tight_layout()
    path = os.path.join(FIG_DIR, 'user_demographics.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"[EDA] Saved: {path}")
    return path


def plot_correlation_heatmap(df: pd.DataFrame):
    numeric = df.select_dtypes(include=[np.number])
    corr = numeric.corr()
    fig, ax = plt.subplots(figsize=(12, 10))
    fig.set_facecolor('#0f172a')
    ax.set_facecolor('#1e293b')
    sns.heatmap(corr, cmap='coolwarm', annot=True, fmt='.2f', ax=ax,
                linewidths=0.5, linecolor='#0f172a',
                annot_kws={'color': 'white', 'size': 9})
    ax.set_title('Feature Correlation Heatmap', fontsize=18, fontweight='bold', color='white')
    ax.tick_params(colors='white')
    plt.tight_layout()
    path = os.path.join(FIG_DIR, 'correlation_heatmap.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"[EDA] Saved: {path}")
    return path


def plot_model_comparison(results: dict):
    names = list(results.keys())
    rmses = [r['rmse'] for r in results.values()]
    r2s = [r['r2'] for r in results.values()]

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.set_facecolor('#0f172a')
    colors = ['#818cf8', '#f472b6', '#34d399']

    axes[0].set_facecolor('#1e293b')
    axes[0].bar(names, rmses, color=colors)
    axes[0].set_title('Model RMSE Comparison', color='white', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('RMSE', color='white')
    axes[0].tick_params(colors='white')

    axes[1].set_facecolor('#1e293b')
    axes[1].bar(names, r2s, color=colors)
    axes[1].set_title('Model R² Score Comparison', color='white', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('R² Score', color='white')
    axes[1].tick_params(colors='white')

    plt.tight_layout()
    path = os.path.join(FIG_DIR, 'model_comparison.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor='#0f172a')
    plt.close()
    print(f"[EDA] Saved: {path}")
    return path
