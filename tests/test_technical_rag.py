# ============================================================================
# Technical RAG System Verification
# ============================================================================
# Purpose: Verify RAG performance on the ArXiv technical dataset
# ============================================================================

import sys
import logging
from pathlib import Path

# Setup paths
current_file = Path(__file__).resolve()
project_root = current_file.parent.parent
sys.path.append(str(project_root))

from src.generation.rag_pipeline import RAGPipeline

def run_test():
    print("\n" + "="*60)
    print("TECHNICAL RAG VERIFICATION (ArXiv Dataset)")
    print("="*60)

    pipeline = RAGPipeline()
    
    # Test Query 1: Inference-Time Scaling
    query = "What is GTS and how does it relate to inference-time scaling?"
    print(f"\nQUERY 1: {query}")
    result = pipeline.run(query)
    
    print("\nANSWER:")
    print(result['answer'])
    
    print("\nSOURCES:")
    for src in result['sources']:
        print(f"- {src['metadata'].get('filename')} (Score: {src['score']:.4f})")

    # Test Query 2: Multimodal LLMs
    query = "What are the intrinsic capabilities of multimodal LLMs according to the DenseMLLM paper?"
    print(f"\nQUERY 2: {query}")
    result = pipeline.run(query)
    
    print("\nANSWER:")
    print(result['answer'])
    
    print("\nSOURCES:")
    for src in result['sources']:
        print(f"- {src['metadata'].get('filename')} (Score: {src['score']:.4f})")

    print("\n" + "="*60)

if __name__ == "__main__":
    run_test()
