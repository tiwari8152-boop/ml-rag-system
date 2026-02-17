
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.generation.rag_pipeline import RAGPipeline
from transformers import AutoTokenizer
from src.data_processing.config import LLM_MODEL_NAME, MODELS_DIR

def debug_context(query):
    print(f"DEBUGGING QUERY: '{query}'")
    
    # 1. Initialize Pipeline
    pipeline = RAGPipeline()
    
    # 2. Retrieve Documents
    print("\n1. RETRIEVAL STEP:")
    results = pipeline.search_engine.search(query, limit=3)
    
    if not results:
        print("❌ No documents found!")
        return
        
    for i, res in enumerate(results):
        print(f"   [Chunk {i}] Score: {res.score:.4f} | Source: {res.metadata.get('filename')}")
        print(f"   Preview: {res.text[:100]}...")

    # 3. Construct Prompt (Simulating logic from rag_pipeline.py)
    context_text = "\n\n".join([f"[Source: {res.metadata.get('filename', 'Unknown')}]\n{res.text}" for res in results])
    
    from src.data_processing.config import RAG_PROMPT_TEMPLATE
    full_prompt = RAG_PROMPT_TEMPLATE.format(context=context_text, query=query)
    
    print("\n2. PROMPT ANALYSIS:")
    print(f"   Prompt Character Length: {len(full_prompt)}")
    
    # 4. Token Check
    tokenizer = AutoTokenizer.from_pretrained(LLM_MODEL_NAME, cache_dir=str(MODELS_DIR))
    tokens = tokenizer.encode(full_prompt)
    token_count = len(tokens)
    
    print(f"   Token Count: {token_count}")
    print(f"   Model Limit: 512")
    
    if token_count > 512:
        print(f"🚨 CRITICAL WARNING: Prompt exceeds model limit by {token_count - 512} tokens!")
        print("   The model is likely truncating the END of the prompt (where the question is).")
        print("   This explains why it returns generic answers or 'no'!")
    else:
        print("✅ Prompt fits within context window.")

if __name__ == "__main__":
    debug_context("What is the specific regularization loss mentioned?")
