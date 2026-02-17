# ============================================================================
# RAG System E2E Verification Script
# ============================================================================
# Purpose: Verify the end-to-end functionality of the RAG pipeline
# Steps:
#   1. Initialize the RAGPipeline (loads models)
#   2. Execute a test query
#   3. Verify both retrieval and generation worked
# ============================================================================

import sys
import logging
from pathlib import Path

# Setup paths
current_file = Path(__file__).resolve()
project_root = current_file.parent.parent
sys.path.append(str(project_root))

# Import RAG Pipeline
from src.generation.rag_pipeline import RAGPipeline

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("rag_verification")

def run_rag_verification():
    """
    Run a full E2E test of the RAG system.
    """
    print("\n" + "="*60)
    print("STARTING E2E RAG SYSTEM VERIFICATION")
    print("="*60)

    try:
        # Step 1: Initialize Pipeline
        print("\n[STEP 1] Initializing RAG Pipeline (Loading models)...")
        pipeline = RAGPipeline()
        print("✅ Pipeline initialized successfully.")

        # Step 2: Run Query
        print("\n[STEP 2] Running Test Query...")
        query = "What is the computational framework for Algebraic Quantum Intelligence?"
        print(f"Query: '{query}'")
        
        result = pipeline.run(query)
        
        # Step 3: Validate Results
        print("\n[STEP 3] Validating Results...")
        
        print("\nGenerated Answer:")
        print("-" * 20)
        print(result['answer'])
        print("-" * 20)

        if result['answer'] and len(result['answer']) > 5:
            print("✅ Answer looks valid.")
        else:
            print("❌ Answer is unexpectedly short or empty.")
            return

        print("\nRetrieved Sources:")
        if result['sources']:
            print(f"✅ Found {len(result['sources'])} relevant sources.")
            for i, src in enumerate(result['sources']):
                print(f"  {i+1}. {src['metadata'].get('filename')} (Score: {src['score']:.4f})")
        else:
            print("⚠️ No sources found (Check if data was indexed correctly).")

    except Exception as e:
        print(f"\n❌ Verification failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return

    print("\n" + "="*60)
    print("E2E RAG SYSTEM VERIFICATION COMPLETE")
    print("="*60 + "\n")

if __name__ == "__main__":
    run_rag_verification()
