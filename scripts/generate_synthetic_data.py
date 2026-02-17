# ============================================================================
# Synthetic Data Generation CLI Script
# ============================================================================
# Purpose: Orchestrate the generation of training data from the command line.
# Usage: python scripts/generate_synthetic_data.py
# ============================================================================

import sys
from pathlib import Path

# Add project root to sys.path to allow imports from 'src'
# Path(__file__) is this script
# .parent is 'scripts/'
# .parent is 'ml-rag-system/'
project_root = Path(__file__).resolve().parent.parent
if str(project_root) not in sys.path:
    sys.path.append(str(project_root))

# Import the generator class
from src.data_processing.synthetic_gen import SyntheticDatasetGenerator
# Import configuration for paths
from src.data_processing.config import PROCESSED_DATA_DIR

def run_gen():
    """
    Main execution logic for synthetic data generation.
    """
    print("\n" + "="*70)
    print("🚀 GENERATING SYNTHETIC TECHNICAL DATASET")
    print("="*70)
    
    # 1. Initialize the Generator
    # Note: This will load the LLM into memory (~1GB RAM)
    print("\n[1/3] Initializing LLM...")
    generator = SyntheticDatasetGenerator()
    
    # 2. Locate chunks
    # We look for the processed ArXiv chunks
    chunks_path = PROCESSED_DATA_DIR / "all_documents_chunks.jsonl"
    print(f"[2/3] Reading source chunks from: {chunks_path.name}")
    
    # 3. Process records
    # We remove the limit to process all available chunks for high-scale retraining
    print("[3/3] Generating Question-Answer pairs (this will take longer due to scale)...")
    dataset = generator.process_chunks(chunks_path)
    
    # 4. Save results
    if dataset:
        generator.save_dataset(dataset)
        print("\n" + "="*70)
        print(f"✅ SUCCESS: Created {len(dataset)} training records!")
        print(f"📁 Location: data/processed/synthetic_dataset.jsonl")
        print("="*70 + "\n")
    else:
        print("\n❌ Error: No data was generated. Check logs above.")

if __name__ == "__main__":
    # Handle possible keyboard interrupt cleanly
    try:
        run_gen()
    except KeyboardInterrupt:
        print("\n🛑 Generation stopped by user.")
        sys.exit(0)
