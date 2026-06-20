// app.py - Simple Flask server to expose demo UI and report
import os
from flask import Flask, send_from_directory, render_template_string

app = Flask(__name__, static_folder=".", static_url_path="")

# Serve the index.html from demo_project
@app.route('/')
def home():
    return send_from_directory('demo_project', 'index.html')

# Serve the report via a simple route (iframe src can point to /report)
@app.route('/report')
def report():
    return send_from_directory('travel_capstone', 'report.html')

# Serve static assets (CSS, JS, images, figures)
@app.route('/<path:filename>')
def static_files(filename):
    # Try demo_project first, then travel_capstone, then assets
    for folder in ['demo_project', 'travel_capstone', 'assets']:
        full_path = os.path.join(folder, filename)
        if os.path.isfile(full_path):
            return send_from_directory(folder, filename)
    return "File not found", 404

if __name__ == "__main__":
    # Use host 0.0.0.0 to allow external access
    app.run(host='0.0.0.0', port=5000, debug=False)
