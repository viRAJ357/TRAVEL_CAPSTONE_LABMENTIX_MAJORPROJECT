"""
app_hf.py - Voyage Analytics: Gradio App for Hugging Face Spaces
"""
import os
import json
import joblib
import numpy as np
import pandas as pd
import gradio as gr

# Load model
MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models')
model = joblib.load(os.path.join(MODEL_DIR, 'latest_model.pkl'))

# Load metadata
meta_path = os.path.join(MODEL_DIR, 'model_metadata.json')
with open(meta_path) as f:
    metadata = json.load(f)

# Maps
FLIGHT_TYPE_MAP = {'Economic': 0, 'Premium': 1, 'First Class': 2}
AGENCY_MAP = {'FlyingDrops': 0, 'Rainbow': 1, 'CloudFy': 2}
GENDER_MAP = {'Male': 0, 'Female': 1}

FIG_DIR = os.path.join(os.path.dirname(__file__), 'travel_capstone', 'figures')


def predict_price(flight_type, agency, duration, distance, month, day_of_week, age, gender):
    features = pd.DataFrame([{
        'time': float(duration),
        'distance': float(distance),
        'flightType_enc': FLIGHT_TYPE_MAP.get(flight_type, 0),
        'agency_enc': AGENCY_MAP.get(agency, 1),
        'month': int(month),
        'dayofweek': int(day_of_week),
        'age': int(age),
        'gender_enc': GENDER_MAP.get(gender, 0),
    }])
    prediction = model.predict(features)[0]
    return f"${prediction:,.2f} USD"


# Build chart paths
chart_files = [
    'price_distribution.png', 'flight_type_comparison.png',
    'top_destinations.png', 'agency_share.png',
    'price_over_time.png', 'user_demographics.png',
    'correlation_heatmap.png', 'model_comparison.png'
]
chart_paths = [os.path.join(FIG_DIR, f) for f in chart_files if os.path.exists(os.path.join(FIG_DIR, f))]

# CSS
custom_css = """
.gradio-container {
    max-width: 1200px !important;
    background: #0f172a !important;
}
.gr-button-primary {
    background: linear-gradient(135deg, #818cf8, #f472b6) !important;
    border: none !important;
}
footer { display: none !important; }
"""

# Build Gradio App
with gr.Blocks(css=custom_css, title="Voyage Analytics - MLOps", theme=gr.themes.Base(
    primary_hue="indigo",
    secondary_hue="pink",
    neutral_hue="slate",
    font=gr.themes.GoogleFont("Inter"),
).set(
    body_background_fill="#0f172a",
    block_background_fill="#1e293b",
    block_border_color="rgba(255,255,255,0.08)",
    input_background_fill="#273549",
    block_title_text_color="#f1f5f9",
    body_text_color="#f1f5f9",
    block_label_text_color="#94a3b8",
)) as demo:

    gr.Markdown("""
    # ✈️ Voyage Analytics: Integrating MLOps in Travel
    ### Productionization of ML Systems | Labmentix Capstone Project
    ---
    """)

    with gr.Tab("🔮 Flight Price Prediction"):
        gr.Markdown("### Enter flight details to get an ML-powered price estimate")
        with gr.Row():
            with gr.Column():
                flight_type = gr.Dropdown(choices=["Economic", "Premium", "First Class"], value="Economic", label="Flight Type")
                agency = gr.Dropdown(choices=["Rainbow", "CloudFy", "FlyingDrops"], value="Rainbow", label="Agency")
                duration = gr.Slider(0.5, 15, value=2.5, step=0.5, label="Flight Duration (hours)")
                distance = gr.Slider(100, 5000, value=500, step=50, label="Distance (km)")
            with gr.Column():
                month = gr.Slider(1, 12, value=6, step=1, label="Travel Month")
                day_of_week = gr.Slider(0, 6, value=2, step=1, label="Day of Week (0=Mon, 6=Sun)")
                age = gr.Slider(18, 80, value=30, step=1, label="Passenger Age")
                gender = gr.Dropdown(choices=["Male", "Female"], value="Male", label="Gender")

        predict_btn = gr.Button("🔮 Predict Flight Price", variant="primary", size="lg")
        output = gr.Textbox(label="Predicted Price", lines=1, scale=1)
        predict_btn.click(predict_price, inputs=[flight_type, agency, duration, distance, month, day_of_week, age, gender], outputs=output)

    with gr.Tab("📊 EDA Visualizations"):
        gr.Markdown("### Exploratory Data Analysis on 271K+ flight records")
        with gr.Row():
            for i in range(0, min(len(chart_paths), 2)):
                gr.Image(value=chart_paths[i], label=chart_files[i].replace('.png','').replace('_',' ').title(), height=300)
        with gr.Row():
            for i in range(2, min(len(chart_paths), 4)):
                gr.Image(value=chart_paths[i], label=chart_files[i].replace('.png','').replace('_',' ').title(), height=300)
        with gr.Row():
            for i in range(4, min(len(chart_paths), 6)):
                gr.Image(value=chart_paths[i], label=chart_files[i].replace('.png','').replace('_',' ').title(), height=300)
        with gr.Row():
            for i in range(6, min(len(chart_paths), 8)):
                gr.Image(value=chart_paths[i], label=chart_files[i].replace('.png','').replace('_',' ').title(), height=300)

    with gr.Tab("🤖 Model Metrics"):
        gr.Markdown("### Production Model Performance")
        with gr.Row():
            gr.Textbox(value=metadata.get('model_name', 'N/A'), label="Best Model", interactive=False)
            gr.Textbox(value=str(metadata.get('metrics', {}).get('rmse', 'N/A')), label="RMSE", interactive=False)
            gr.Textbox(value=str(metadata.get('metrics', {}).get('r2', 'N/A')), label="R2 Score", interactive=False)
            gr.Textbox(value=str(metadata.get('metrics', {}).get('mae', 'N/A')), label="MAE", interactive=False)
        gr.Markdown(f"""
        **Features Used:** `{', '.join(metadata.get('features', []))}`

        **Training Timestamp:** `{metadata.get('timestamp', 'N/A')}`
        """)

    with gr.Tab("⚙️ MLOps Pipeline"):
        gr.Markdown("""
        ### End-to-End MLOps Pipeline Architecture

        | Step | Component | Description |
        |------|-----------|-------------|
        | 1 | **Data Ingestion** | Load flights (271K), hotels (40K), users (1.3K) CSV datasets |
        | 2 | **Schema Validation** | Validate column names, data types, and completeness |
        | 3 | **EDA & Visualization** | Generate 8 analytical charts with dark-themed aesthetics |
        | 4 | **Preprocessing** | Feature engineering, encoding, merging, cleaning |
        | 5 | **Model Training** | Train Linear Regression, Random Forest, Gradient Boosting |
        | 6 | **Model Evaluation** | Compare RMSE, MAE, R2 across all models |
        | 7 | **Model Registry** | Auto-select best model, persist with versioned metadata |
        | 8 | **API Serving** | Flask REST API + Gradio UI for real-time predictions |

        ---
        *Built with scikit-learn, Flask, Gradio, and Hugging Face Spaces*
        """)

    gr.Markdown("---\n*Voyage Analytics - Labmentix Capstone Project 2026*")


if __name__ == "__main__":
    demo.launch()
