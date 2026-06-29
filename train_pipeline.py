"""
train_pipeline.py – End-to-end MLOps training pipeline runner for Voyage Analytics.
Run this file to execute the full pipeline: ingest → validate → preprocess → train → evaluate → register.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from voyage_analytics.data_pipeline import load_datasets, validate_schema, preprocess_flights, get_features_and_target
from voyage_analytics.model_training import train_models, select_best_model, save_model
from voyage_analytics.analysis import (
    plot_price_distribution, plot_flight_type_comparison,
    plot_top_destinations, plot_agency_share,
    plot_price_over_time, plot_user_demographics,
    plot_correlation_heatmap, plot_model_comparison
)

DATA_DIR = r"C:\Users\nikhi\Downloads\travel_capstone dataset-20260629T043455Z-3-001\travel_capstone dataset"

FEATURE_COLS = ['time', 'distance', 'flightType_enc', 'agency_enc', 'month', 'dayofweek', 'age', 'gender_enc']

if __name__ == '__main__':
    print("=" * 60)
    print("  VOYAGE ANALYTICS - MLOps Training Pipeline")
    print("=" * 60)

    # Step 1: Load
    print("\n[Step 1] Data Ingestion...")
    datasets = load_datasets(DATA_DIR)

    # Step 2: Validate
    print("\n[Step 2] Schema Validation...")
    is_valid = validate_schema(datasets)
    if not is_valid:
        print("[Pipeline] Schema validation failed. Exiting.")
        sys.exit(1)

    # Step 3: EDA Visualizations
    print("\n[Step 3] Generating EDA Visualizations...")
    plot_price_distribution(datasets['flights'])
    plot_flight_type_comparison(datasets['flights'])
    plot_top_destinations(datasets['hotels'])
    plot_agency_share(datasets['flights'])
    plot_price_over_time(datasets['flights'])
    plot_user_demographics(datasets['users'])

    # Step 4: Preprocessing
    print("\n[Step 4] Preprocessing...")
    processed = preprocess_flights(datasets['flights'], datasets['users'])
    X, y = get_features_and_target(processed)
    print(f"  Feature matrix: {X.shape}, Target: {y.shape}")

    # Step 5: Correlation Heatmap (after preprocessing)
    plot_correlation_heatmap(processed.select_dtypes(include='number').head(5000))

    # Step 6: Train Models
    print("\n[Step 5] Model Training & Evaluation...")
    results, X_train, X_test, y_train, y_test = train_models(X, y)

    # Step 7: Plot model comparison
    print("\n[Step 6] Plotting Model Comparison...")
    plot_model_comparison(results)

    # Step 8: Select best model
    print("\n[Step 7] Model Selection...")
    best_name = select_best_model(results)
    best_pipeline = results[best_name]['pipeline']
    best_metrics = {
        'rmse': results[best_name]['rmse'],
        'mae': results[best_name]['mae'],
        'r2': results[best_name]['r2'],
    }

    # Step 9: Save / Register model
    print("\n[Step 8] Model Registration...")
    save_model(best_pipeline, best_name, best_metrics, FEATURE_COLS)

    print("\n" + "=" * 60)
    print(f"  Pipeline Complete! Best Model: {best_name}")
    print(f"  RMSE: {best_metrics['rmse']} | MAE: {best_metrics['mae']} | R2: {best_metrics['r2']}")
    print("=" * 60)
