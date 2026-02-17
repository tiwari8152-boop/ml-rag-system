# ============================================================================
# RAG Pipeline Module
# ============================================================================
# Purpose: Orchestrate the retrieval and generation phases
# This module:
#   1. Receives a user query
#   2. Retrieves relevant context using the VectorSearchEngine
#   3. Formats a prompt with context and query
#   4. Generates an answer using the Generator
# ============================================================================

# Import logging for tracking operations
import logging
# Import typing for type hinting
from typing import Dict, List

# Import our custom modules
from src.retrieval.search import HybridSearchEngine
from src.generation.generator import Generator
from src.data_processing.config import RAG_PROMPT_TEMPLATE

# ============================================================================
# SETUP LOGGING
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# RAG PIPELINE CLASS
# ============================================================================
class RAGPipeline:
    """
    End-to-end pipeline for Retrieval-Augmented Generation.
    """
    
    def __init__(self, collection_name: str = "DocumentChunk"):
        """
        Initialize the pipeline with Hybrid Search and LLM Generator.
        """
        logger.info("Initializing RAG Pipeline with Hybrid Search...")
        self.search_engine = HybridSearchEngine(collection_name)
        self.generator = Generator()
        logger.info("RAG Pipeline initialized.")

    def run(self, query: str, top_k: int = 3, use_hybrid: bool = True, model_type: str = "lora_rag", use_rag: bool = True) -> Dict:
        """
        Execute the full RAG flow.
        
        Args:
            query (str): The user query
            top_k (int): Number of context chunks to retrieve
            use_hybrid (bool): Whether to use hybrid (True) or vector-only search
            model_type (str): "base_pure", "base_rag", or "lora_rag"
            use_rag (bool): whether to retrieve context or not
            
        Returns:
            Dict: Result containing answer and source metadata
        """
        logger.info(f"Processing Query: '{query}' (RAG: {use_rag}, Hybrid: {use_hybrid}, Model: {model_type})")
        
        context_text = ""
        sources = []
        
        # 1. Retrieval Phase (Only if RAG is enabled)
        if use_rag:
            try:
                # Our HybridSearchEngine handles the fusion logic internally
                results = self.search_engine.search(query, limit=top_k)
                
                if not results:
                    logger.warning("No relevant context found for the query.")
                    context_text = "No relevant context available."
                    sources = []
                else:
                    # Concatenate retrieved chunks into a single context block
                    context_text = "\n\n".join([f"[Source: {res.metadata.get('filename', 'Unknown')}]\n{res.text}" for res in results])
                    sources = [res.to_dict() for res in results]
                    
            except Exception as e:
                logger.error(f"Retrieval phase failed: {str(e)}")
                context_text = "Error during retrieval."
                sources = []

        # 2. Generation Phase
        # Construct the final prompt using the template
        if not use_rag:
            # Pure Generation
            prompt = f"Question: {query}\nAnswer:"
            # Ensure we use base model for pure generation
            model_type = "base" 
            logger.info("Using Pure Generation prompt (No Context).")
        else:
            # --- CRITICAL FIX: TRUNCATE CONTEXT FOR FLAN-T5 (512 TOKEN LIMIT) ---
            # We must ensure the Prompt + Query fits within 512 tokens.
            # We'll use a rough character approximation (1 token ~= 4 chars) to be safe/fast.
            # Target context length: ~1600 chars (~400 tokens).
            
            # 1. Truncate context string if too long
            max_context_chars = 1500 # Safe buffer
            if len(context_text) > max_context_chars:
                context_text = context_text[:max_context_chars] + "...(truncated)"
                logger.info(f"Truncated context to {max_context_chars} chars to fit model window.")
            
            if model_type == "lora_rag" or model_type == "lora":
                from src.data_processing.config import SPECIALIZED_RAG_PROMPT
                prompt = SPECIALIZED_RAG_PROMPT.format(context=context_text, query=query)
                # Ensure generator knows to use loRA
                model_type = "lora"
                logger.info("Using Specialized prompt for LoRA model.")
            else:
                # Base RAG
                prompt = RAG_PROMPT_TEMPLATE.format(context=context_text, query=query)
                model_type = "base"
                logger.info("Using Standard prompt for Base model.")
        
        logger.info(f"Generating answer using {model_type} model...")
        answer = self.generator.generate(prompt, model_type=model_type)
        
        # 3. Return combined result
        return {
            "query": query,
            "answer": answer,
            "context_used": context_text,
            "sources": sources
        }

# ============================================================================
# MAIN EXECUTION (TESTING)
# ============================================================================
if __name__ == "__main__":
    """
    Test the RAG Pipeline directly
    """
    pipeline = RAGPipeline()
    query = "What is Algebraic Quantum Intelligence?"
    result = pipeline.run(query)
    
    print("\n" + "="*60)
    print(f"QUERY: {result['query']}")
    print("-" * 60)
    print(f"ANSWER: {result['answer']}")
    print("-" * 60)
    print("SOURCES:")
    for src in result['sources']:
        print(f"- {src['metadata'].get('filename')} (Score: {src['score']:.4f})")
    print("="*60 + "\n")
