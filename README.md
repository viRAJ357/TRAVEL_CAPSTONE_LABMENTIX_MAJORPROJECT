# MAJOR PROJECT LABMENTIX – Travel Capstone

![Project Logo](assets/logo_placeholder_1781955250463.png)

## Overview
A comprehensive playground for data analysis, a polished UI demo, and a travel‑capstone project. The repository contains:
- **Python analysis script** (`analysis.py`) that generates an HTML report with visualizations.
- **Demo UI** (`demo_project/`) showcasing the report via an iframe, dark‑mode toggle, thumbnail grid, and lightbox.
- **Flask server** (`app.py`) for easy public deployment.
- **Automated launch script** (`run_all.bat`) that sets up the environment, runs the analysis, starts a local server, and opens the UI.

## Project Structure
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

## Getting Started
1. **Clone the repository** (or add a remote if you already have a local copy):
   ```bash
   git clone https://github.com/viRAJ357/TRAVEL_CAPSTONE_LABMENTIX_MAJORPROJECT.git
   cd TRAVEL_CAPSTONE_LABMENTIX_MAJORPROJECT
   ```
2. **Install dependencies** (preferably in a virtual environment):
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   pip install -r requirements.txt
   pip install Flask   # for public server
   ```
3. **Run the full project**:
   ```bash
   run_all.bat
   ```
   - This will generate the report, start a local HTTP server on port 8000, and open the demo UI.
4. **Public deployment (optional)**:
   ```bash
   python app.py   # serves UI and report on http://0.0.0.0:5000
   ```

## Pushing Updates to GitHub
If you make changes locally and want to push them:
```bash
# Add all changes
git add .
# Commit with a meaningful message
git commit -m "Update demo UI with dark mode and lightbox"
# Push to the remote repository
git push origin main
```
> **Note:** You need write access to the repository and proper Git credentials configured on your machine.

## License
[MIT License](LICENSE)

---
*Built with love to demonstrate a modern, responsive, and scalable web project.*
