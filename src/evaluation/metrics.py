# ============================================================================
# MODEL EVALUATION MODULE
# ============================================================================
# Purpose: Quantitatively measure the quality of generated technical answers.
#          We use ROUGE (Recall-Oriented Understudy for Gisting Evaluation) 
#          to compare model outputs against ground truth ArXiv abstracts.
# ============================================================================

# 1. Import logging for execution tracking
import logging
# 2. Import typing for structured results
from typing import Dict, List
# 3. Import numpy for mathematical operations (mean/std)
import numpy as np

# 4. Import ROUGE from torchmetrics or evaluate (requires: pip install rouge_score)
try:
    from rouge_score import rouge_scorer
except ImportError:
    print("❌ Error: 'rouge_score' not found. Run 'pip install rouge_score' to continue.")

logger = logging.getLogger(__name__)

class TechnicalEvaluator:
    """
    Evaluator class to calculate technical accuracy metrics.
    """
    def __init__(self):
        # 5. Initialize the ROUGE scorer with standard technical metrics:
        #    - rouge1: Unigram overlap (vocabulary breadth)
        #    - rouge2: Bigram overlap (technical phrase structure)
        #    - rougeL: Longest Common Subsequence (fluency)
        self.scorer = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)

    def calculate_rouge(self, prediction: str, reference: str) -> Dict[str, float]:
        """
        Calculate ROUGE scores for a single prediction-reference pair.
        """
        # 6. Perform the comparison
        scores = self.scorer.score(reference, prediction)
        
        # 7. Extract the F1-score for each metric (the harmonic mean of precision/recall)
        return {
            "rouge1": scores['rouge1'].fmeasure,
            "rouge2": scores['rouge2'].fmeasure,
            "rougeL": scores['rougeL'].fmeasure
        }

    def aggregate_results(self, all_scores: List[Dict[str, float]]) -> Dict[str, float]:
        """
        Calculate the average performance across a batch of evaluations.
        """
        if not all_scores:
            return {}
            
        # 8. Use list comprehension to collect all instances of each metric
        r1 = [s['rouge1'] for s in all_scores]
        r2 = [s['rouge2'] for s in all_scores]
        rl = [s['rougeL'] for s in all_scores]
        
        # 9. Calculate the mean (average) score
        return {
            "avg_rouge1": float(np.mean(r1)),
            "avg_rouge2": float(np.mean(r2)),
            "avg_rougeL": float(np.mean(rl))
        }

# ============================================================================
# Interview Tip for Evaluation:
# "To validate our fine-tuning, we didn't just 'look' at the answers. I 
# implemented a ROUGE-based evaluation pipeline. We specifically look at 
# ROUGE-2 (Bigram overlap) because technical academic language relies on 
# precise two-word concepts (like 'Neural Network' or 'Vector Space'). 
# A higher ROUGE-2 score directly indicates better domain-specific fluency."
# ============================================================================
