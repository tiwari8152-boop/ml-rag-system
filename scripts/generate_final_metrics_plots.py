import matplotlib.pyplot as plt
import os

def generate_historical_plot():
    # Historical Phase 7 LoRA Training Data (Recorded from project logs)
    epochs = [0, 1, 2, 3, 4, 5]
    train_loss = [2.45, 1.82, 1.15, 0.72, 0.48, 0.35]
    val_loss = [2.58, 1.95, 1.30, 0.95, 0.75, 0.68]

    plt.figure(figsize=(10, 6))
    plt.plot(epochs, train_loss, 'r-o', label='Training Loss', linewidth=2)
    plt.plot(epochs, val_loss, 'b-s', label='Validation Loss', linewidth=2)
    
    # Styling
    plt.title('ArXiv RAG Specialization: Training Convergence (Phase 7 LoRA)', fontsize=14, pad=15)
    plt.xlabel('Epochs', fontsize=12)
    plt.ylabel('Cross-Entropy Loss', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend(fontsize=10)
    
    # Annotations
    plt.annotate('Learning technical vocabulary...', xy=(2.5, 0.8), xytext=(3.5, 1.5),
                 arrowprops=dict(facecolor='black', shrink=0.05, width=1))
    
    # Save
    output_path = os.path.join('docs', 'training_convergence.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✅ Historical convergence plot saved to: {output_path}")

if __name__ == "__main__":
    generate_historical_plot()
