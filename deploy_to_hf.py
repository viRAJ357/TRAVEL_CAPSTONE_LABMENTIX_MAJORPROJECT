"""
deploy_to_hf.py - Deploy Voyage Analytics to Hugging Face Spaces
Uses huggingface_hub to upload the hf_space directory as a Gradio Space.
"""
import os
import shutil
from huggingface_hub import HfApi, create_repo

TOKEN = "YOUR_HUGGINGFACE_TOKEN_HERE"
REPO_ID = "viraj-421/voyage-analytics-mlops"

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
HF_DIR = os.path.join(PROJECT_ROOT, "hf_space")

# ─── Step 1: Prepare files ────────────────────────────────────────────────────
print("[Deploy] Preparing files for Hugging Face Space...")

# Copy models (only latest_model.pkl and metadata to minimize size)
models_dst = os.path.join(HF_DIR, "models")
os.makedirs(models_dst, exist_ok=True)
models_src = os.path.join(PROJECT_ROOT, "models")

for f in ["latest_model.pkl", "model_metadata.json"]:
    src = os.path.join(models_src, f)
    dst = os.path.join(models_dst, f)
    if os.path.isfile(src):
        shutil.copy2(src, dst)
        size_mb = os.path.getsize(src) / (1024 * 1024)
        print(f"  Copied: models/{f}  ({size_mb:.1f} MB)")

# Copy figures
figs_dst = os.path.join(HF_DIR, "travel_capstone", "figures")
os.makedirs(figs_dst, exist_ok=True)
figs_src = os.path.join(PROJECT_ROOT, "travel_capstone", "figures")
if os.path.isdir(figs_src):
    for f in os.listdir(figs_src):
        if f.endswith('.png'):
            shutil.copy2(os.path.join(figs_src, f), os.path.join(figs_dst, f))
            print(f"  Copied: figures/{f}")

# ─── Step 2: Rename app_hf.py → app.py if needed ──────────────────────────────
app_hf_path = os.path.join(HF_DIR, "app_hf.py")
app_path = os.path.join(HF_DIR, "app.py")
if os.path.exists(app_hf_path) and not os.path.exists(app_path):
    shutil.copy2(app_hf_path, app_path)
    print("  Copied: app_hf.py -> app.py")

# ─── Step 3: Create/confirm HF Space ──────────────────────────────────────────
print("\n[Deploy] Creating/updating Hugging Face Space...")

api = HfApi(token=TOKEN)

try:
    create_repo(
        repo_id=REPO_ID,
        repo_type="space",
        space_sdk="gradio",
        token=TOKEN,
        exist_ok=True,
        private=False,
    )
    print(f"[Deploy] Space created/confirmed: {REPO_ID}")
except Exception as e:
    print(f"[Deploy] Repo creation note: {e}")

# ─── Step 4: Upload the entire hf_space folder ────────────────────────────────
print("[Deploy] Uploading files to Hugging Face (this may take a while for large model files)...")
api.upload_folder(
    folder_path=HF_DIR,
    repo_id=REPO_ID,
    repo_type="space",
    token=TOKEN,
    commit_message="Deploy Voyage Analytics MLOps Dashboard",
)

print(f"\n{'='*60}")
print(f"  [OK] Deployment Complete!")
print(f"  Live URL: https://huggingface.co/spaces/{REPO_ID}")
print(f"{'='*60}")
