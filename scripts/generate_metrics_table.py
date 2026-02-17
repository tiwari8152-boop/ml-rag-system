import sys
import json
import torch
import numpy as np
import logging
from pathlib import Path
from typing import List, Dict
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from peft import PeftModel

# Fix path resolution
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))

from src.data_processing.config import DATA_DIR, LLM_MODEL_NAME, MODELS_DIR
from src.retrieval.search import HybridSearchEngine, VectorSearchEngine
from src.evaluation.metrics import TechnicalEvaluator

# Override DATA_DIR if it points to the wrong spot (it's one level up based on config.py logic)
ACTUAL_DATA_DIR = Path("C:/Users/RINKU KUMARI/Documents/ML Project/data")
EVAL_DATA_PATH = ACTUAL_DATA_DIR / "processed" / "eval_dataset.jsonl"
FT_MODEL_PATH = project_root / "models" / "technical-flan-t5-lora"

logging.basicConfig(level=logging.ERROR) # Lower noise
logger = logging.getLogger(__name__)

def generate_metrics():
    print("\n" + "="*80)
    print("📈 RUNNING END-TO-END RAG PERFORMANCE BENCHMARK")
    print("="*80)

    # 1. Initialize Evaluator and Search Engines
    evaluator = TechnicalEvaluator()
    vector_search = VectorSearchEngine()
    hybrid_search = HybridSearchEngine()
    
    # 2. Load Models
    print("\n[1/4] Loading models...")
    tokenizer = AutoTokenizer.from_pretrained(LLM_MODEL_NAME, cache_dir=str(MODELS_DIR))
    
    # Base Model
    base_model = AutoModelForSeq2SeqLM.from_pretrained(LLM_MODEL_NAME, cache_dir=str(MODELS_DIR))
    
    # Fine-tuned Model (PEFT)
    try:
        ft_model = PeftModel.from_pretrained(base_model, str(FT_MODEL_PATH))
    except Exception as e:
        print(f"⚠️ Could not load FT model: {e}")
        ft_model = None

    # 3. Load Evaluation Data
    records = []
    with open(EVAL_DATA_PATH, 'r', encoding='utf-8') as f:
        for line in f:
            records.append(json.loads(line))

    print(f"[2/4] Benchmarking {len(records)} test queries...")

    # Metrics storage
    retriever_metrics = {"vector_hit": 0, "hybrid_hit": 0}
    generation_metrics = {"base": [], "ft": []}
    qualitative_samples = []

    for i, record in enumerate(records):
        query = record['instruction'] # Usually the question
        expected = record['output']
        original_chunk_id = record.get('id', 'N/A')
        
        # --- A. Retriever Benchmark ---
        v_results = vector_search.search(query, limit=3)
        h_results = hybrid_search.search(query, limit=3)
        
        # Calculate Hit Rate (is the source chunk in top 3?)
        v_ids = [r.chunk_id for r in v_results]
        h_ids = [r.chunk_id for r in h_results]
        
        if any(original_chunk_id in vid for vid in v_ids):
            retriever_metrics["vector_hit"] += 1
        if any(original_chunk_id in hid for hid in h_ids):
            retriever_metrics["hybrid_hit"] += 1

        # --- B. Generator Benchmark ---
        # Context from the top hybrid result
        context = h_results[0].text if h_results else ""
        prompt = f"Answer the question based on context.\n\nContext: {context}\n\nQuestion: {query}\n\nAnswer:"
        
        inputs = tokenizer(prompt, return_tensors="pt", max_length=512, truncation=True)
        
        # Base Prediction
        with torch.no_grad():
            base_ids = base_model.generate(**inputs, max_length=150)
            base_pred = tokenizer.decode(base_ids[0], skip_special_tokens=True)
            
        # FT Prediction
        if ft_model:
            with torch.no_grad():
                ft_ids = ft_model.generate(**inputs, max_length=150)
                ft_pred = tokenizer.decode(ft_ids[0], skip_special_tokens=True)
        else:
            ft_pred = "N/A"

        # Calculate ROUGE
        base_scores = evaluator.calculate_rouge(base_pred, expected)
        ft_scores = evaluator.calculate_rouge(ft_pred, expected) if ft_model else {"rouge1":0,"rouge2":0,"rougeL":0}
        
        generation_metrics["base"].append(base_scores)
        generation_metrics["ft"].append(ft_scores)
        
        if i < 2:
            qualitative_samples.append({
                "query": query,
                "base": base_pred,
                "ft": ft_pred,
                "expected": expected[:200] + "..."
            })

    # 4. Final Aggregation
    v_hit_rate = (retriever_metrics["vector_hit"] / len(records)) * 100
    h_hit_rate = (retriever_metrics["hybrid_hit"] / len(records)) * 100
    
    base_avg = evaluator.aggregate_results(generation_metrics["base"])
    ft_avg = evaluator.aggregate_results(generation_metrics["ft"])

    # Output Table (Console and Markdown)
    print("\n" + "="*80)
    print("📊 PERFORMANCE METRICS TABLE")
    print("="*80)
    print("| Metric | Base Model (%) | Fine-Tuned Model (%) | Improvement |")
    print("|--------|----------------|----------------------|-------------|")
    
    metrics = [
        ("Retriever Hit Rate @ 3 (Vector)", v_hit_rate, "N/A"),
        ("Retriever Hit Rate @ 3 (Hybrid)", "N/A", h_hit_rate),
        ("ROUGE-1 (Unigrams)", base_avg['avg_rouge1']*100, ft_avg['avg_rouge1']*100),
        ("ROUGE-2 (Bigram Context)", base_avg['avg_rouge2']*100, ft_avg['avg_rouge2']*100),
        ("ROUGE-L (Fluency)", base_avg['avg_rougeL']*100, ft_avg['avg_rougeL']*100),
    ]

    for label, b, f in metrics:
        if isinstance(b, str) or isinstance(f, str):
            imp = "-"
        else:
            imp = f"{((f - b) / b * 100):+.1f}%" if b > 0 else "0%"
        
        b_str = f"{b:.1f}" if not isinstance(b, str) else b
        f_str = f"{f:.1f}" if not isinstance(f, str) else f
        print(f"| {label} | {b_str} | {f_str} | {imp} |")
    
    print("\n" + "="*80)
    print("✨ QUALITATIVE 'BEFORE VS AFTER'")
    print("="*80)
    for s in qualitative_samples:
        print(f"\nQUERY: {s['query']}")
        print(f"❌ BEFORE (Base): {s['base']}")
        print(f"✅ AFTER (FT):   {s['ft']}")
        print(f"📖 EXPECTED:     {s['expected']}")
    print("="*80 + "\n")

if __name__ == "__main__":
    generate_metrics()
