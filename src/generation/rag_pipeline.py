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
            from src.data_processing.config import PHI3_PURE_PROMPT, PHI3_SYSTEM_PROMPT
            prompt = PHI3_PURE_PROMPT.format(system_prompt=PHI3_SYSTEM_PROMPT, query=query)
            model_type = "phi3" 
            logger.info("Using Phi-3 Pure Generation prompt (No Context).")
        else:
            # --- CONTEXT TRUNCATION ---
            # Phi-3 has 4k context, but we want to stay efficient. 
            # We'll allow up to 2500 chars (~600-700 tokens) for context.
            max_context_chars = 2500
            if len(context_text) > max_context_chars:
                context_text = context_text[:max_context_chars] + "...(truncated)"
                logger.info(f"Truncated context to {max_context_chars} chars.")
            
            from src.data_processing.config import PHI3_RAG_PROMPT, PHI3_SYSTEM_PROMPT
            
            if model_type == "lora_rag":
                # Specialized mode: Use "Expert" persona in system prompt
                expert_system_prompt = "You are a Senior Research Scientist. Provide deep technical insights using highly precise scientific terminology."
                prompt = PHI3_RAG_PROMPT.format(
                    system_prompt=expert_system_prompt,
                    context=context_text,
                    query=query
                )
                model_type = "phi3"
                logger.info("Using Phi-3 Specialized (Expert) prompt.")
            else:
                # Standard RAG
                prompt = PHI3_RAG_PROMPT.format(
                    system_prompt=PHI3_SYSTEM_PROMPT,
                    context=context_text,
                    query=query
                )
                model_type = "phi3"
                logger.info("Using Phi-3 Standard RAG prompt.")
        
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
