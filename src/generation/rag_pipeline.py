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
from src.retrieval.search import VectorSearchEngine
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
        Initialize the pipeline by setting up retrieval and generation components.
        """
        logger.info("Initializing RAG Pipeline...")
        self.search_engine = VectorSearchEngine(collection_name)
        self.generator = Generator()
        logger.info("RAG Pipeline initialized.")

    def run(self, query: str, top_k: int = 3) -> Dict:
        """
        Execute the full RAG flow.
        
        Args:
            query (str): The user query
            top_k (int): Number of context chunks to retrieve
            
        Returns:
            Dict: Result containing answer and source metadata
        """
        logger.info(f"Processing RAG query: '{query}'")
        
        # 1. Retrieval Phase
        try:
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
        prompt = RAG_PROMPT_TEMPLATE.format(context=context_text, query=query)
        
        logger.info("Generating answer...")
        answer = self.generator.generate(prompt)
        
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
