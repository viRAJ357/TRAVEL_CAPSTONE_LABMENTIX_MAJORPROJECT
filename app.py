"""
app.py – Voyage Analytics: MLOps Flask API + Dashboard Server
Serves:
  /              → Beautiful MLOps Dashboard UI
  /api/predict   → Flight price prediction endpoint
  /api/metrics   → Model performance metrics
  /api/health    → Health check
  /report        → EDA HTML report
"""
import os
import json
import numpy as np
from flask import Flask, render_template_string, request, jsonify, send_from_directory, send_file

app = Flask(__name__, static_folder='.', static_url_path='')

# ─── Route: EDA Report ────────────────────────────────────────────────────────
@app.route('/report')
def report():
    return send_from_directory('travel_capstone', 'report.html')

# ─── Route: Static figures ────────────────────────────────────────────────────
@app.route('/figures/<path:filename>')
def figures(filename):
    return send_from_directory(os.path.join('travel_capstone', 'figures'), filename)

# ─── Route: Health Check ──────────────────────────────────────────────────────
@app.route('/api/health')
def health():
    return jsonify({'status': 'ok', 'service': 'Voyage Analytics MLOps API'})

# ─── Route: Model Metrics ─────────────────────────────────────────────────────
@app.route('/api/metrics')
def metrics():
    meta_path = os.path.join('models', 'model_metadata.json')
    if not os.path.exists(meta_path):
        return jsonify({'error': 'Model not trained yet. Run train_pipeline.py first.'}), 404
    with open(meta_path) as f:
        meta = json.load(f)
    return jsonify(meta)

# ─── Route: Predict ───────────────────────────────────────────────────────────
@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        from voyage_analytics.model_training import load_model
        import pandas as pd

        model = load_model()
        data = request.get_json()

        FLIGHT_TYPE_MAP = {'economic': 0, 'premium': 1, 'firstClass': 2}
        AGENCY_MAP = {'FlyingDrops': 0, 'Rainbow': 1, 'CloudFy': 2}
        GENDER_MAP = {'male': 0, 'female': 1}

        features = pd.DataFrame([{
            'time': float(data.get('time', 2.0)),
            'distance': float(data.get('distance', 500)),
            'flightType_enc': FLIGHT_TYPE_MAP.get(data.get('flightType', 'economic'), 0),
            'agency_enc': AGENCY_MAP.get(data.get('agency', 'Rainbow'), 1),
            'month': int(data.get('month', 6)),
            'dayofweek': int(data.get('dayofweek', 2)),
            'age': int(data.get('age', 30)),
            'gender_enc': GENDER_MAP.get(data.get('gender', 'male'), 0),
        }])

        prediction = model.predict(features)[0]
        return jsonify({
            'predicted_price': round(float(prediction), 2),
            'currency': 'USD',
            'model': 'Voyage Analytics Price Predictor',
        })
    except FileNotFoundError:
        return jsonify({'error': 'No trained model found. Please run train_pipeline.py first.'}), 503
    except Exception as e:
        return jsonify({'error': str(e)}), 400


# ─── Route: Main Dashboard ────────────────────────────────────────────────────
@app.route('/')
def dashboard():
    return render_template_string(DASHBOARD_HTML)


DASHBOARD_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Voyage Analytics – MLOps Dashboard</title>
  <meta name="description" content="Voyage Analytics: Integrating MLOps in Travel – A full productionization of ML systems for travel price prediction."/>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800;900&family=Inter:wght@400;500;600&display=swap" rel="stylesheet"/>
  <style>
    :root{
      --bg: #0f172a;
      --surface: #1e293b;
      --surface2: #273549;
      --primary: #818cf8;
      --secondary: #f472b6;
      --accent: #34d399;
      --warning: #fbbf24;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --border: rgba(255,255,255,0.08);
      --glass: rgba(255,255,255,0.05);
    }
    *{box-sizing:border-box;margin:0;padding:0}
    html{scroll-behavior:smooth}
    body{font-family:'Inter',sans-serif;background:var(--bg);color:var(--text);min-height:100vh;}

    /* NAV */
    nav{position:sticky;top:0;z-index:100;background:rgba(15,23,42,0.9);backdrop-filter:blur(16px);border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:space-between;padding:1rem 4%;}
    .nav-brand{font-family:'Outfit',sans-serif;font-size:1.4rem;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
    .nav-links{display:flex;gap:2rem;}
    .nav-links a{text-decoration:none;color:var(--muted);font-size:.9rem;font-weight:500;transition:color .2s;}
    .nav-links a:hover{color:var(--primary);}
    .badge{background:linear-gradient(135deg,var(--primary),var(--secondary));color:white;padding:.3rem .8rem;border-radius:20px;font-size:.75rem;font-weight:600;}

    /* HERO */
    .hero{padding:6rem 4% 4rem;text-align:center;position:relative;overflow:hidden;}
    .hero::before{content:'';position:absolute;top:-200px;left:50%;transform:translateX(-50%);width:800px;height:800px;background:radial-gradient(circle,rgba(129,140,248,.15),transparent 70%);pointer-events:none;}
    .hero-tag{display:inline-block;border:1px solid var(--primary);color:var(--primary);padding:.3rem 1rem;border-radius:20px;font-size:.8rem;font-weight:600;margin-bottom:1.5rem;letter-spacing:.05em;}
    .hero h1{font-family:'Outfit',sans-serif;font-size:clamp(2.5rem,6vw,4.5rem);font-weight:900;line-height:1.1;margin-bottom:1.2rem;}
    .hero h1 span{background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
    .hero p{color:var(--muted);font-size:1.1rem;max-width:600px;margin:0 auto 2.5rem;}
    .hero-btns{display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;}
    .btn-primary{background:linear-gradient(135deg,var(--primary),var(--secondary));color:white;border:none;padding:.85rem 2rem;border-radius:12px;font-size:1rem;font-weight:600;cursor:pointer;text-decoration:none;transition:transform .2s,box-shadow .2s;}
    .btn-primary:hover{transform:translateY(-3px);box-shadow:0 10px 30px rgba(129,140,248,.4);}
    .btn-outline{background:transparent;color:var(--text);border:1px solid var(--border);padding:.85rem 2rem;border-radius:12px;font-size:1rem;font-weight:600;cursor:pointer;text-decoration:none;transition:all .2s;}
    .btn-outline:hover{border-color:var(--primary);color:var(--primary);}

    /* STATS */
    .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1.5rem;padding:0 4% 4rem;}
    .stat-card{background:var(--glass);border:1px solid var(--border);border-radius:16px;padding:2rem;text-align:center;backdrop-filter:blur(10px);transition:transform .3s,border-color .3s;}
    .stat-card:hover{transform:translateY(-5px);border-color:var(--primary);}
    .stat-icon{font-size:2rem;margin-bottom:.8rem;}
    .stat-val{font-family:'Outfit',sans-serif;font-size:2.2rem;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
    .stat-label{color:var(--muted);font-size:.85rem;margin-top:.3rem;}

    /* SECTION */
    section{padding:4rem 4%;}
    .section-title{font-family:'Outfit',sans-serif;font-size:2rem;font-weight:700;margin-bottom:.5rem;}
    .section-sub{color:var(--muted);margin-bottom:2.5rem;}

    /* PIPELINE */
    .pipeline{display:flex;gap:0;align-items:center;flex-wrap:wrap;justify-content:center;margin:2rem 0;}
    .pipe-step{background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:1.5rem;text-align:center;width:130px;flex-shrink:0;transition:transform .3s,border-color .3s;}
    .pipe-step:hover{transform:translateY(-5px);border-color:var(--primary);}
    .pipe-step .icon{font-size:2rem;margin-bottom:.5rem;}
    .pipe-step .label{font-size:.8rem;font-weight:600;color:var(--muted);}
    .pipe-arrow{color:var(--primary);font-size:1.5rem;margin:0 .5rem;}

    /* CHARTS GRID */
    .charts-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(400px,1fr));gap:1.5rem;}
    .chart-card{background:var(--surface);border:1px solid var(--border);border-radius:16px;overflow:hidden;cursor:pointer;transition:transform .3s,box-shadow .3s;}
    .chart-card:hover{transform:translateY(-5px);box-shadow:0 20px 40px rgba(0,0,0,.4);}
    .chart-card img{width:100%;height:260px;object-fit:cover;display:block;}
    .chart-caption{padding:1rem;font-size:.9rem;font-weight:600;color:var(--muted);border-top:1px solid var(--border);}

    /* PREDICT FORM */
    .predict-card{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:2.5rem;max-width:700px;margin:0 auto;}
    .form-grid{display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;margin-bottom:2rem;}
    .form-group label{display:block;color:var(--muted);font-size:.85rem;font-weight:600;margin-bottom:.4rem;letter-spacing:.05em;}
    .form-group input,.form-group select{width:100%;background:var(--surface2);border:1px solid var(--border);border-radius:10px;padding:.8rem 1rem;color:var(--text);font-size:.95rem;font-family:'Inter',sans-serif;transition:border-color .2s;}
    .form-group input:focus,.form-group select:focus{outline:none;border-color:var(--primary);}
    .predict-result{display:none;text-align:center;padding:2rem;background:linear-gradient(135deg,rgba(129,140,248,.1),rgba(244,114,182,.1));border:1px solid var(--primary);border-radius:12px;margin-top:1.5rem;}
    .predict-result .price{font-family:'Outfit',sans-serif;font-size:3.5rem;font-weight:900;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
    .predict-result .label{color:var(--muted);font-size:.9rem;margin-top:.3rem;}

    /* MODEL METRICS */
    .metrics-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1.5rem;}
    .metric-card{background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:1.8rem;text-align:center;}
    .metric-val{font-family:'Outfit',sans-serif;font-size:2.5rem;font-weight:800;margin-bottom:.3rem;}
    .metric-label{color:var(--muted);font-size:.85rem;}
    .rmse{color:var(--primary);}
    .r2{color:var(--accent);}
    .mae{color:var(--secondary);}
    .model-name{color:var(--warning);}

    /* MLOPS STEPS */
    .mlops-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1.5rem;}
    .mlops-card{background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:2rem;}
    .mlops-card .icon{font-size:2.5rem;margin-bottom:1rem;}
    .mlops-card h3{font-family:'Outfit',sans-serif;font-size:1.1rem;font-weight:700;margin-bottom:.5rem;}
    .mlops-card p{color:var(--muted);font-size:.88rem;line-height:1.6;}

    /* LIGHTBOX */
    .lightbox{position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(0,0,0,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:999;transition:opacity .3s;}
    .lightbox.hidden{opacity:0;pointer-events:none;}
    .lightbox img{max-width:90%;max-height:80%;border-radius:12px;box-shadow:0 25px 50px -12px rgba(0,0,0,.8);}
    .lightbox .close{position:absolute;top:1.5rem;right:2rem;font-size:2.5rem;color:white;cursor:pointer;transition:transform .2s;}
    .lightbox .close:hover{transform:scale(1.1);}
    .lightbox .caption{color:white;margin-top:1rem;font-size:1rem;font-weight:600;}

    /* FOOTER */
    footer{text-align:center;padding:3rem;color:var(--muted);border-top:1px solid var(--border);font-size:.9rem;}
    footer span{color:var(--primary);}

    @media(max-width:640px){
      .form-grid{grid-template-columns:1fr;}
      .pipe-arrow{display:none;}
      .pipeline{gap:1rem;}
    }
  </style>
</head>
<body>

<!-- NAV -->
<nav>
  <div class="nav-brand">✈ Voyage Analytics</div>
  <div class="nav-links">
    <a href="#home">Home</a>
    <a href="#pipeline">Pipeline</a>
    <a href="#eda">EDA</a>
    <a href="#predict">Predict</a>
    <a href="#metrics">Metrics</a>
  </div>
  <span class="badge">MLOps v1.0</span>
</nav>

<!-- HERO -->
<div class="hero" id="home">
  <div class="hero-tag">🚀 Productionization of ML Systems</div>
  <h1>Voyage Analytics<br/><span>Integrating MLOps in Travel</span></h1>
  <p>An end-to-end ML pipeline for flight price prediction. Data ingestion → Validation → EDA → Training → Model Registry → API Serving.</p>
  <div class="hero-btns">
    <a class="btn-primary" href="#predict">Try Price Prediction</a>
    <a class="btn-outline" href="#pipeline">View Pipeline</a>
  </div>
</div>

<!-- STATS -->
<div class="stats">
  <div class="stat-card">
    <div class="stat-icon">✈️</div>
    <div class="stat-val">271K+</div>
    <div class="stat-label">Flight Records</div>
  </div>
  <div class="stat-card">
    <div class="stat-icon">🏨</div>
    <div class="stat-val">40K+</div>
    <div class="stat-label">Hotel Bookings</div>
  </div>
  <div class="stat-card">
    <div class="stat-icon">👥</div>
    <div class="stat-val">1,340</div>
    <div class="stat-label">Unique Users</div>
  </div>
  <div class="stat-card">
    <div class="stat-icon">🤖</div>
    <div class="stat-val">3</div>
    <div class="stat-label">ML Models Trained</div>
  </div>
  <div class="stat-card">
    <div class="stat-icon">🏙️</div>
    <div class="stat-val">10+</div>
    <div class="stat-label">City Destinations</div>
  </div>
</div>

<!-- PIPELINE -->
<section id="pipeline">
  <div class="section-title">MLOps Pipeline</div>
  <div class="section-sub">End-to-end ML system — from raw data to production API.</div>
  <div class="pipeline">
    <div class="pipe-step"><div class="icon">📦</div><div class="label">Data Ingestion</div></div>
    <div class="pipe-arrow">→</div>
    <div class="pipe-step"><div class="icon">✅</div><div class="label">Validation</div></div>
    <div class="pipe-arrow">→</div>
    <div class="pipe-step"><div class="icon">🔬</div><div class="label">EDA & Analysis</div></div>
    <div class="pipe-arrow">→</div>
    <div class="pipe-step"><div class="icon">⚙️</div><div class="label">Preprocessing</div></div>
    <div class="pipe-arrow">→</div>
    <div class="pipe-step"><div class="icon">🧠</div><div class="label">Model Training</div></div>
    <div class="pipe-arrow">→</div>
    <div class="pipe-step"><div class="icon">🏆</div><div class="label">Model Selection</div></div>
    <div class="pipe-arrow">→</div>
    <div class="pipe-step"><div class="icon">🚀</div><div class="label">API Serving</div></div>
  </div>
  <div class="mlops-grid" style="margin-top:3rem;">
    <div class="mlops-card">
      <div class="icon">📦</div>
      <h3>Data Ingestion & Validation</h3>
      <p>Automated loading of flights, hotels, and users CSV datasets with schema validation, missing value detection, and data quality checks.</p>
    </div>
    <div class="mlops-card">
      <div class="icon">🔬</div>
      <h3>Exploratory Data Analysis</h3>
      <p>Comprehensive EDA with interactive charts — price distributions, agency comparisons, temporal trends, and user demographics.</p>
    </div>
    <div class="mlops-card">
      <div class="icon">🧠</div>
      <h3>Multi-Model Training</h3>
      <p>Three models trained in parallel: Linear Regression, Random Forest, and Gradient Boosting. Automatic cross-validation and comparison.</p>
    </div>
    <div class="mlops-card">
      <div class="icon">🏆</div>
      <h3>Model Registry</h3>
      <p>Best model automatically selected by RMSE, persisted with versioned metadata, and promoted to the production registry via joblib.</p>
    </div>
    <div class="mlops-card">
      <div class="icon">🔌</div>
      <h3>REST API Serving</h3>
      <p>Flask-based REST API endpoints for real-time price prediction, health monitoring, and model metrics exposure.</p>
    </div>
    <div class="mlops-card">
      <div class="icon">🔄</div>
      <h3>CI/CD Pipeline</h3>
      <p>GitHub Actions workflow for automated linting, testing, and model re-training on every push to the main branch.</p>
    </div>
  </div>
</section>

<!-- EDA SECTION -->
<section id="eda">
  <div class="section-title">Exploratory Data Analysis</div>
  <div class="section-sub">Click any chart to zoom in. All visualizations generated from real travel data.</div>
  <div class="charts-grid">
    <div class="chart-card" onclick="openLightbox('/figures/price_distribution.png','Flight Price Distribution')">
      <img src="/figures/price_distribution.png" alt="Price Distribution" onerror="this.src='https://via.placeholder.com/400x260/1e293b/818cf8?text=Run+train_pipeline.py'"/>
      <div class="chart-caption">📊 Flight Price Distribution</div>
    </div>
    <div class="chart-card" onclick="openLightbox('/figures/flight_type_comparison.png','Flight Type Comparison')">
      <img src="/figures/flight_type_comparison.png" alt="Flight Type Comparison" onerror="this.src='https://via.placeholder.com/400x260/1e293b/818cf8?text=Run+train_pipeline.py'"/>
      <div class="chart-caption">✈️ Flight Type vs Price</div>
    </div>
    <div class="chart-card" onclick="openLightbox('/figures/top_destinations.png','Top Destinations')">
      <img src="/figures/top_destinations.png" alt="Top Destinations" onerror="this.src='https://via.placeholder.com/400x260/1e293b/818cf8?text=Run+train_pipeline.py'"/>
      <div class="chart-caption">🏙️ Top Hotel Destinations</div>
    </div>
    <div class="chart-card" onclick="openLightbox('/figures/agency_share.png','Agency Share')">
      <img src="/figures/agency_share.png" alt="Agency Share" onerror="this.src='https://via.placeholder.com/400x260/1e293b/818cf8?text=Run+train_pipeline.py'"/>
      <div class="chart-caption">🏢 Booking Agency Market Share</div>
    </div>
    <div class="chart-card" onclick="openLightbox('/figures/price_over_time.png','Price Over Time')">
      <img src="/figures/price_over_time.png" alt="Price Over Time" onerror="this.src='https://via.placeholder.com/400x260/1e293b/818cf8?text=Run+train_pipeline.py'"/>
      <div class="chart-caption">📈 Average Price Over Time</div>
    </div>
    <div class="chart-card" onclick="openLightbox('/figures/user_demographics.png','User Demographics')">
      <img src="/figures/user_demographics.png" alt="User Demographics" onerror="this.src='https://via.placeholder.com/400x260/1e293b/818cf8?text=Run+train_pipeline.py'"/>
      <div class="chart-caption">👥 User Demographics</div>
    </div>
    <div class="chart-card" onclick="openLightbox('/figures/correlation_heatmap.png','Correlation Heatmap')">
      <img src="/figures/correlation_heatmap.png" alt="Correlation Heatmap" onerror="this.src='https://via.placeholder.com/400x260/1e293b/818cf8?text=Run+train_pipeline.py'"/>
      <div class="chart-caption">🔥 Feature Correlation Heatmap</div>
    </div>
    <div class="chart-card" onclick="openLightbox('/figures/model_comparison.png','Model Comparison')">
      <img src="/figures/model_comparison.png" alt="Model Comparison" onerror="this.src='https://via.placeholder.com/400x260/1e293b/818cf8?text=Run+train_pipeline.py'"/>
      <div class="chart-caption">🤖 Model Performance Comparison</div>
    </div>
  </div>
</section>

<!-- PREDICT SECTION -->
<section id="predict">
  <div class="section-title">✈️ Flight Price Prediction</div>
  <div class="section-sub">Enter flight details below to get a real-time ML-powered price estimate.</div>
  <div class="predict-card">
    <div class="form-grid">
      <div class="form-group">
        <label>FLIGHT TYPE</label>
        <select id="flightType">
          <option value="economic">Economic</option>
          <option value="premium">Premium</option>
          <option value="firstClass">First Class</option>
        </select>
      </div>
      <div class="form-group">
        <label>AGENCY</label>
        <select id="agency">
          <option value="Rainbow">Rainbow</option>
          <option value="CloudFy">CloudFy</option>
          <option value="FlyingDrops">FlyingDrops</option>
        </select>
      </div>
      <div class="form-group">
        <label>FLIGHT DURATION (hours)</label>
        <input type="number" id="time" value="2.5" step="0.5" min="0.5" max="20"/>
      </div>
      <div class="form-group">
        <label>DISTANCE (km)</label>
        <input type="number" id="distance" value="500" step="50" min="100" max="5000"/>
      </div>
      <div class="form-group">
        <label>TRAVEL MONTH (1-12)</label>
        <input type="number" id="month" value="6" min="1" max="12"/>
      </div>
      <div class="form-group">
        <label>DAY OF WEEK (0=Mon, 6=Sun)</label>
        <input type="number" id="dayofweek" value="2" min="0" max="6"/>
      </div>
      <div class="form-group">
        <label>PASSENGER AGE</label>
        <input type="number" id="age" value="30" min="18" max="80"/>
      </div>
      <div class="form-group">
        <label>GENDER</label>
        <select id="gender">
          <option value="male">Male</option>
          <option value="female">Female</option>
        </select>
      </div>
    </div>
    <button class="btn-primary" style="width:100%;font-size:1.1rem;padding:1rem;" onclick="predictPrice()">
      🔮 Predict Flight Price
    </button>
    <div class="predict-result" id="predict-result">
      <div class="price" id="price-output">$0.00</div>
      <div class="label">Estimated Flight Price (USD)</div>
    </div>
  </div>
</section>

<!-- METRICS SECTION -->
<section id="metrics">
  <div class="section-title">📊 Model Performance Metrics</div>
  <div class="section-sub">Live metrics from the production model registry.</div>
  <div class="metrics-grid" id="metrics-grid">
    <div class="metric-card">
      <div class="metric-val model-name" id="model-name">—</div>
      <div class="metric-label">Best Model</div>
    </div>
    <div class="metric-card">
      <div class="metric-val rmse" id="rmse-val">—</div>
      <div class="metric-label">RMSE</div>
    </div>
    <div class="metric-card">
      <div class="metric-val r2" id="r2-val">—</div>
      <div class="metric-label">R² Score</div>
    </div>
    <div class="metric-card">
      <div class="metric-val mae" id="mae-val">—</div>
      <div class="metric-label">MAE</div>
    </div>
  </div>
  <div style="text-align:center;margin-top:2rem;">
    <button class="btn-outline" onclick="loadMetrics()">🔄 Refresh Metrics</button>
  </div>
</section>

<!-- FOOTER -->
<footer>
  <p><span>Voyage Analytics</span> – Integrating MLOps in Travel | Built with Flask, Scikit-learn & Passion 🚀</p>
  <p style="margin-top:.5rem;font-size:.8rem;">Labmentix Capstone Project 2026</p>
</footer>

<!-- LIGHTBOX -->
<div class="lightbox hidden" id="lightbox" onclick="closeLightbox(event)">
  <span class="close" onclick="document.getElementById('lightbox').classList.add('hidden')">×</span>
  <img id="lb-img" src="" alt=""/>
  <div class="caption" id="lb-caption"></div>
</div>

<script>
  // Load metrics on page load
  window.addEventListener('DOMContentLoaded', loadMetrics);

  function loadMetrics() {
    fetch('/api/metrics')
      .then(r => r.json())
      .then(data => {
        if (data.error) return;
        document.getElementById('model-name').textContent = data.model_name || '—';
        document.getElementById('rmse-val').textContent = data.metrics?.rmse ?? '—';
        document.getElementById('r2-val').textContent = data.metrics?.r2 ?? '—';
        document.getElementById('mae-val').textContent = data.metrics?.mae ?? '—';
      })
      .catch(() => {});
  }

  function predictPrice() {
    const payload = {
      flightType: document.getElementById('flightType').value,
      agency: document.getElementById('agency').value,
      time: parseFloat(document.getElementById('time').value),
      distance: parseFloat(document.getElementById('distance').value),
      month: parseInt(document.getElementById('month').value),
      dayofweek: parseInt(document.getElementById('dayofweek').value),
      age: parseInt(document.getElementById('age').value),
      gender: document.getElementById('gender').value,
    };

    const btn = document.querySelector('#predict button');
    btn.textContent = '⏳ Predicting...';
    btn.disabled = true;

    fetch('/api/predict', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(payload)
    })
    .then(r => r.json())
    .then(data => {
      const result = document.getElementById('predict-result');
      result.style.display = 'block';
      if (data.predicted_price !== undefined) {
        document.getElementById('price-output').textContent = '$' + data.predicted_price.toLocaleString();
      } else {
        document.getElementById('price-output').textContent = data.error || 'Error';
      }
    })
    .catch(e => {
      document.getElementById('predict-result').style.display = 'block';
      document.getElementById('price-output').textContent = 'Run train_pipeline.py first!';
    })
    .finally(() => {
      btn.textContent = '🔮 Predict Flight Price';
      btn.disabled = false;
    });
  }

  function openLightbox(src, caption) {
    document.getElementById('lb-img').src = src;
    document.getElementById('lb-caption').textContent = caption;
    document.getElementById('lightbox').classList.remove('hidden');
  }

  function closeLightbox(e) {
    if (e.target.id === 'lightbox') {
      document.getElementById('lightbox').classList.add('hidden');
    }
  }
</script>
</body>
</html>
"""


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
