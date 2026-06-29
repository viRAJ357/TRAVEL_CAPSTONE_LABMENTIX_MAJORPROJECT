"""
data_pipeline.py – Data ingestion, validation, and preprocessing for Voyage Analytics.
"""
import os
import pandas as pd
import numpy as np


DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'travel_capstone', 'travel_capstone dataset')


def load_datasets(data_dir: str = DATA_DIR):
    """Load all three datasets and return them as a dict of DataFrames."""
    paths = {
        'flights': os.path.join(data_dir, 'flights.csv'),
        'hotels':  os.path.join(data_dir, 'hotels.csv'),
        'users':   os.path.join(data_dir, 'users.csv'),
    }
    datasets = {}
    for name, path in paths.items():
        df = pd.read_csv(path)
        datasets[name] = df
        print(f"[DataPipeline] Loaded '{name}': {df.shape}")
    return datasets


def validate_schema(datasets: dict) -> bool:
    """Validate expected columns exist in each dataset."""
    expected = {
        'flights': ['travelCode', 'userCode', 'from', 'to', 'flightType', 'price', 'time', 'distance', 'agency', 'date'],
        'hotels':  ['travelCode', 'userCode', 'name', 'place', 'days', 'price', 'total', 'date'],
        'users':   ['code', 'company', 'name', 'gender', 'age'],
    }
    all_valid = True
    for name, cols in expected.items():
        df = datasets.get(name)
        if df is None:
            print(f"[Validation] FAIL: '{name}' not found!")
            all_valid = False
            continue
        missing = [c for c in cols if c not in df.columns]
        if missing:
            print(f"[Validation] FAIL: '{name}' missing columns: {missing}")
            all_valid = False
        else:
            print(f"[Validation] PASS: '{name}' schema is valid.")
    return all_valid


def preprocess_flights(flights: pd.DataFrame, users: pd.DataFrame) -> pd.DataFrame:
    """Clean and enrich the flights dataset."""
    df = flights.copy()
    # Drop duplicates
    df.drop_duplicates(inplace=True)
    # Handle missing values
    df.dropna(subset=['price', 'distance', 'time', 'flightType', 'agency'], inplace=True)
    # Parse date
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df['month'] = df['date'].dt.month
    df['dayofweek'] = df['date'].dt.dayofweek
    df['year'] = df['date'].dt.year
    # Encode categoricals
    df['flightType_enc'] = df['flightType'].map({'economic': 0, 'premium': 1, 'firstClass': 2})
    df['agency_enc'] = df['agency'].map({'FlyingDrops': 0, 'Rainbow': 1, 'CloudFy': 2})
    # Merge user info
    merged = df.merge(users[['code', 'gender', 'age', 'company']], left_on='userCode', right_on='code', how='left')
    merged['gender_enc'] = merged['gender'].map({'male': 0, 'female': 1})
    return merged


def get_features_and_target(df: pd.DataFrame):
    """Extract feature matrix X and target y for ML training."""
    feature_cols = ['time', 'distance', 'flightType_enc', 'agency_enc', 'month', 'dayofweek', 'age', 'gender_enc']
    df_clean = df.dropna(subset=feature_cols + ['price'])
    X = df_clean[feature_cols]
    y = df_clean['price']
    return X, y
