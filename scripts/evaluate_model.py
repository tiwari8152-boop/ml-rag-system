# ============================================================================
# TECHNICAL RAG EVALUATION SCRIPT
# ============================================================================
# Purpose: Benchmark our model's ability to answer technical questions 
#          against the ground truth ArXiv abstracts.
# ============================================================================

import sys
import json
import logging
from pathlib import Path
from typing import List, Dict

# Setup project path so we can import from 'src'
project_root = Path(__file__).resolve().parent.parent
if str(project_root) not in sys.path:
    sys.path.append(str(project_root))

# 1. Import our custom components
from src.evaluation.metrics import TechnicalEvaluator
from src.data_processing.config import DATA_DIR
from src.generation.rag_pipeline import RAGPipeline

# Setup standardized logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_evaluation(num_samples: int = 10):
    """
    Run evaluation on the dataset using real Phi-3 inference.
    """
    test_file = DATA_DIR / "processed" / "eval_dataset.jsonl"
    
    if not test_file.exists():
        logger.error(f"❌ Test file not found at: {test_file}")
        return

    # Initialize components
    evaluator = TechnicalEvaluator()
    pipeline = RAGPipeline()
    all_scores = []

    print("\n" + "="*70)
    print("🔬 STARTING REAL-WORLD PHI-3 RAG EVALUATION")
    print("="*70)

    # Load and evaluate
    with open(test_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        # Evaluate a subset to keep it fast for this final demo
        subset = lines[:num_samples]
        
        for i, line in enumerate(subset):
            record = json.loads(line)
            query = record['input']
            reference = record['output']
            
            print(f"\n[Test {i+1}/{len(subset)}] Query: {query[:60]}...")
            
            # REAL INFERENCE
            result = pipeline.run(query, model_type="lora_rag") # Uses specialized mode
            prediction = result['answer']
            
            # Calculate metrics
            scores = evaluator.calculate_rouge(prediction, reference)
            all_scores.append(scores)
            
            print(f"Prediction: {prediction[:100]}...")
            print(f"ROUGE-L Score: {scores['rougeL']:.2f}")

    # Aggregate final results
    summary = evaluator.aggregate_results(all_scores)
    
    print("\n" + "="*70)
    print("🏁 FINAL PHI-3 EVALUATION RESULTS")
    print("="*70)
    print(f"📊 Avg ROUGE-1: {summary['avg_rouge1']:.4f}")
    print(f"📊 Avg ROUGE-2: {summary['avg_rouge2']:.4f}")
    print(f"📊 Avg ROUGE-L: {summary['avg_rougeL']:.4f}")
    print("="*70 + "\n")

    return summary

if __name__ == "__main__":
    # Run a subset of evaluation for verification
    run_evaluation(num_samples=5)
