# MAJOR PROJECT LABMENTIX – Travel Capstone

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)  
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)  
[![Flask](https://img.shields.io/badge/Flask-2.2-green.svg)](https://flask.palletsprojects.com/)  
[![GitHub stars](https://img.shields.io/github/stars/viRAJ357/TRAVEL_CAPSTONE_LABMENTIX_MAJORPROJECT?style=social)](https://github.com/viRAJ357/TRAVEL_CAPSTONE_LABMENTIX_MAJORPROJECT)

![Project Logo](assets/logo_placeholder_1781955250463.png)

---

## 📖 Overview
A **modern, responsive**, and **scalable** showcase of a travel‑capstone data‑analysis project. The repository bundles:
- 📊 **Python analysis script** (`analysis.py`) that creates an interactive HTML report with visualizations.
- 🌐 **Demo UI** (`demo_project/`) – a sleek web front‑end with dark‑mode, glass‑morphism, and light‑box galleries.
- 🚀 **Flask server** (`app.py`) for simple public deployment.
- ⚡ **Automation script** (`run_all.bat`) that sets up the environment, runs the analysis, launches local servers, and opens the UI automatically.

---

## 📁 Project Structure
```mermaid
flowchart TD
    root([Project Root])
    subgraph root
        A[analysis.py]
        B[run.bat]
        C[run_all.bat]
        D[requirements.txt]
        E[app.py]
        F[README.md]
        G[assets]
        H[demo_project]
        I[travel_capstone]
    end
    G --> logo[logo_placeholder.png]
    G --> diagram[architecture_diagram.png]
    G --> screenshot[demo_screenshot.png]
    H --> index[index.html]
    H --> cssStyle[style.css]
    H --> script[script.js]
    I --> report[report.html]
    I --> figures[figures]
    I --> data[sample_travel.csv]
    figures --> heatmap[correlation_heatmap.png]
    figures --> price[price_distribution.png]
    figures --> top[top_destinations.png]
```

---

## 🚀 Getting Started
### 1️⃣ Clone the repo
```bash
git clone https://github.com/viRAJ357/TRAVEL_CAPSTONE_LABMENTIX_MAJORPROJECT.git
cd TRAVEL_CAPSTONE_LABMENTIX_MAJORPROJECT
```
### 2️⃣ Install dependencies (recommended virtual env)
```bash
python -m venv venv
venv\\Scripts\\activate   # Windows
pip install -r requirements.txt
pip install Flask   # for the public server
```
### 3️⃣ Run the full project (one‑click)
```bash
run_all.bat
```
- The script builds the report, starts a local HTTP server on **port 8000**, and opens the demo UI on **port 8001**.

---

## 📱 Public Demo (Optional)
```bash
python app.py
```
Visit `http://0.0.0.0:5000` to view the UI and report from any device on the network.

---

## 🔄 Pushing Updates to GitHub
```bash
# Stage all changes
git add .
# Commit with a clear message
git commit -m "Enhance UI with dark mode & lightbox"
# Push to the remote repository
git push origin main
```
> **Note:** You need write access to the repository and proper Git credentials configured on your machine.

---

## 🛠️ Contributing
Feel free to open issues, submit pull requests, or suggest improvements. See the `CONTRIBUTING.md` for guidelines.

---

## 📄 License
[MIT License](LICENSE)

---

*Built with love to demonstrate a modern, responsive, and scalable web project.*
