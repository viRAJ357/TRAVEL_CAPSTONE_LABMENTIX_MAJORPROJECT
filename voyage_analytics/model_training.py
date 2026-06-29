"""
model_training.py – MLOps-grade training, evaluation, and persistence for Voyage Analytics.
"""
import os
import json
import joblib
import numpy as np
import pandas as pd
from datetime import datetime
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

MODEL_DIR = os.path.join(os.path.dirname(__file__), '..', 'models')
os.makedirs(MODEL_DIR, exist_ok=True)


def train_models(X: pd.DataFrame, y: pd.Series, test_size: float = 0.2, random_state: int = 42):
    """Train multiple models, evaluate, and return results."""
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)

    models = {
        'LinearRegression': Pipeline([
            ('scaler', StandardScaler()),
            ('model', LinearRegression())
        ]),
        'RandomForest': Pipeline([
            ('scaler', StandardScaler()),
            ('model', RandomForestRegressor(n_estimators=100, random_state=random_state, n_jobs=-1))
        ]),
        'GradientBoosting': Pipeline([
            ('scaler', StandardScaler()),
            ('model', GradientBoostingRegressor(n_estimators=100, random_state=random_state))
        ]),
    }

    results = {}
    for name, pipeline in models.items():
        print(f"[Training] Training {name}...")
        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)

        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)

        results[name] = {
            'pipeline': pipeline,
            'rmse': round(rmse, 4),
            'mae': round(mae, 4),
            'r2': round(r2, 4),
            'y_test': y_test.tolist()[:100],
            'y_pred': y_pred.tolist()[:100],
        }
        print(f"  -> RMSE: {rmse:.2f} | MAE: {mae:.2f} | R2: {r2:.4f}")

    return results, X_train, X_test, y_train, y_test


def select_best_model(results: dict) -> str:
    """Select best model based on RMSE."""
    best = min(results.items(), key=lambda x: x[1]['rmse'])
    print(f"[ModelSelection] Best model: {best[0]} (RMSE={best[1]['rmse']})")
    return best[0]


def save_model(pipeline, model_name: str, metrics: dict, feature_cols: list):
    """Save trained model and its metadata."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    model_path = os.path.join(MODEL_DIR, f"{model_name}_{timestamp}.pkl")
    meta_path = os.path.join(MODEL_DIR, 'model_metadata.json')

    joblib.dump(pipeline, model_path)

    metadata = {
        'model_name': model_name,
        'model_path': model_path,
        'timestamp': timestamp,
        'metrics': metrics,
        'features': feature_cols,
    }
    with open(meta_path, 'w') as f:
        json.dump(metadata, f, indent=2)

    # Also save a "latest" version for the API
    latest_path = os.path.join(MODEL_DIR, 'latest_model.pkl')
    joblib.dump(pipeline, latest_path)

    print(f"[ModelRegistry] Model saved: {model_path}")
    print(f"[ModelRegistry] Metadata saved: {meta_path}")
    return model_path, meta_path


def load_model():
    """Load the latest production model."""
    latest_path = os.path.join(MODEL_DIR, 'latest_model.pkl')
    if not os.path.exists(latest_path):
        raise FileNotFoundError("No model found. Please run the training pipeline first.")
    return joblib.load(latest_path)


def load_metadata():
    """Load model metadata."""
    meta_path = os.path.join(MODEL_DIR, 'model_metadata.json')
    if not os.path.exists(meta_path):
        return {}
    with open(meta_path) as f:
        return json.load(f)
