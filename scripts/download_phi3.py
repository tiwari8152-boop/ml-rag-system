
import os
from huggingface_hub import hf_hub_download
from pathlib import Path

# Define project model directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = PROJECT_ROOT / "models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

# Model Repository and Filename
REPO_ID = "microsoft/Phi-3-mini-4k-instruct-gguf"
FILENAME = "Phi-3-mini-4k-instruct-q4.gguf"

print(f"⬇️ Starting download of {FILENAME} from {REPO_ID}...")
print(f"📂 Target directory: {MODELS_DIR}")

try:
    model_path = hf_hub_download(
        repo_id=REPO_ID,
        filename=FILENAME,
        local_dir=str(MODELS_DIR),
        local_dir_use_symlinks=False  # Ensure actual file is present, not just a link
    )
    print(f"\n✅ Download complete!")
    print(f"📍 Model saved at: {model_path}")
    
except Exception as e:
    print(f"\n❌ Login or Download Error: {e}")
    print("Tip: If this is a gated model, run 'huggingface-cli login' first.")
