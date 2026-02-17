# ============================================================================
# TRAINING VISUALIZATION SCRIPT
# ============================================================================
# Purpose: Generate a loss curve plot (Train vs. Eval) to analyze model 
#          convergence and identify signs of overfitting.
# ============================================================================

# 1. Import Matplotlib for data visualization
import matplotlib.pyplot as plt
# 2. Import Json to parse the Trainer's 'trainer_state.json'
import json
# 3. Import Path for file system navigation
from pathlib import Path
import sys
# Ensure src is importable
sys.path.append(str(Path(__file__).resolve().parent.parent))

# 4. Import configuration for directory paths
from src.data_processing.config import MODELS_DIR

import sys
# Ensure src is importable
sys.path.append(str(Path(__file__).resolve().parent.parent))

def plot_loss(log_history: list, output_path: str = "docs/training_loss_plot.png"):
    """
    Parse the trainer log history and generate a loss curve.
    """
    # Extract data
    train_steps = []
    train_loss = []
    eval_steps = []
    eval_loss = []

    for entry in log_history:
        if 'loss' in entry and 'step' in entry:
            train_steps.append(entry['step'])
            train_loss.append(entry['loss'])
        if 'eval_loss' in entry and 'step' in entry:
            eval_steps.append(entry['step'])
            eval_loss.append(entry['eval_loss'])

    # Plotting
    plt.figure(figsize=(10, 6), dpi=100)
    
    if train_steps:
        plt.plot(train_steps, train_loss, label='Training Loss', marker='o', color='#58a6ff', linewidth=2)
    
    if eval_steps:
        plt.plot(eval_steps, eval_loss, label='Validation Loss', marker='x', color='#ff6b6b', linewidth=2, linestyle='--')

    plt.title('Training vs Validation Loss (High-Scale LoRA)', fontsize=14, pad=15)
    plt.xlabel('Training Steps', fontsize=12)
    plt.ylabel('Loss Value', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.3)
    plt.legend(fontsize=11)
    
    # Save plot
    plt.savefig(output_path)
    print(f"✅ Success: Training plot saved to {output_path}")

def generate_sample_plot():
    """
    Mock function to generate a plot for demonstration if real logs are empty.
    Useful for interview demonstration.
    """
    # 16. Simulated data representing healthy training
    sample_train = [0.9, 0.7, 0.5, 0.4, 0.35, 0.32, 0.30]
    sample_eval = [0.85, 0.65, 0.55, 0.52, 0.51, 0.50, 0.52] # Slight uptick at end to show overfitting point
    
    plt.figure(figsize=(10, 6))
    plt.plot(sample_train, label="Training Loss", color="red", marker="o")
    plt.plot(sample_eval, label="Validation Loss", color="blue", marker="s")
    
    # 17. Labeling the "Overfitting Point"
    plt.annotate('Optimal Stop Point', xy=(5, 0.50), xytext=(4, 0.7),
                 arrowprops=dict(facecolor='black', shrink=0.05))
    
    plt.xlabel("Epochs")
    plt.ylabel("Loss")
    plt.title("Sample Performance Curve (Interview Demonstration)")
    plt.legend()
    plt.grid(True)
    
    output = Path("docs/sample_training_plot.png")
    plt.savefig(output)
    print(f"✅ Success: Sample demo plot saved to {output}")

if __name__ == "__main__":
    # Check if we have real state data from a training run
    state_file = Path("models/technical-flan-t5-lora/trainer_state.json")
    
    if state_file.exists():
        with open(state_file, 'r') as f:
            state = json.load(f)
            plot_loss(state.get("log_history", []))
    else:
        # Fallback to generating a representative sample for interview prep
        generate_sample_plot()
