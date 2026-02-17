# ============================================================================
# Vector Search Module
# ============================================================================
# Purpose: Execute semantic searches against the ChromaDB index
# This module:
#   1. Accepts a natural language query
#   2. Converts query to vector embedding
#   3. Retrieves most similar documents from ChromaDB
#   4. Formats results for downstream use
# ============================================================================

# Import typing for type hinting
from typing import List, Dict, Optional
# Import logging for tracking operations
import logging
# Import JSON for metadata parsing
import json
# Import time for performance tracking
import time

# Import ChromaDB client manager (replaces Weaviate)
from .chroma_client import ChromaClientManager
# Import embedding generator
from .embeddings import EmbeddingGenerator

# ============================================================================
# SETUP LOGGING
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# DATA MODELS
# ============================================================================
class SearchResult:
    """
    Standardized container for search results.
    """
    def __init__(self, text: str, score: float, metadata: Dict, chunk_id: str):
        self.text = text
        self.score = score
        self.metadata = metadata
        self.chunk_id = chunk_id
        
    def to_dict(self) -> Dict:
        """Convert to dictionary for API response"""
        return {
            "text": self.text,
            "score": self.score,
            "metadata": self.metadata,
            "chunk_id": self.chunk_id
        }

# ============================================================================
# VECTOR SEARCH ENGINE CLASS
# ============================================================================
class VectorSearchEngine:
    """
    Core search engine for retrieving relevant documents.
    """
    
    def __init__(self, collection_name: str = "DocumentChunk"):
        """
        Initialize the search engine.
        
        Args:
            collection_name (str): Name of the collection to search
        """
        self.collection_name = collection_name
        
        # Initialize connection manager
        self.client_manager = ChromaClientManager(collection_name)
        
        # Initialize embedding generator
        self.embedding_generator = EmbeddingGenerator()
        
    def search(self, query: str, limit: int = 5, threshold: float = 0.0) -> List[SearchResult]:
        """
        Perform a semantic search for a given query.
        
        Args:
            query (str): The user's natural language query
            limit (int): Maximum number of results to return
            threshold (float): Minimum similarity score (0.0 to 1.0)
            
        Returns:
            List[SearchResult]: List of relevant documents
        """
        # Start timer for performance monitoring
        start_time = time.time()
        
        # Guard: Handle empty queries
        if not query or not query.strip():
            logger.warning("Empty search query received. Returning empty results.")
            return []
        
        # Connect to ChromaDB if not already connected
        self.client_manager.connect()
        self.client_manager.create_schema(force_recreate=False)
        collection = self.client_manager.collection
        
        try:
            # Generate embedding for the query string
            # We assume query is a single string, so take the first element [0]
            logger.info(f"Generating embedding for query: '{query}'")
            query_vector = self.embedding_generator.generate_embeddings(query)[0]
            
            # Perform vector search using ChromaDB's query method
            # This finds objects closest to the query vector
            response = collection.query(
                query_embeddings=[query_vector.tolist()],  # ChromaDB expects list of lists
                n_results=limit,                           # Number of results to return
                include=["documents", "metadatas", "distances"]  # What to include in response
            )
            
            # Process and format results
            results = []
            
            # ChromaDB returns results as lists within lists (one list per query)
            if response and response['ids'] and response['ids'][0]:
                ids = response['ids'][0]
                documents = response['documents'][0]
                metadatas = response['metadatas'][0]
                distances = response['distances'][0]
                
                for i in range(len(ids)):
                    # ChromaDB with cosine space returns distances where:
                    # 0 = identical, 2 = opposite
                    # Convert to similarity score: score = 1 - (distance / 2)
                    distance = distances[i]
                    score = 1.0 - (distance / 2.0)
                    
                    # Filter by threshold if specified
                    if score < threshold:
                        continue
                    
                    # Parse metadata JSON string back to dictionary
                    metadata_json = metadatas[i].get('metadata_json', '{}')
                    try:
                        metadata = json.loads(metadata_json)
                    except:
                        metadata = {}
                    
                    # Create result object
                    result = SearchResult(
                        text=documents[i],
                        score=score,
                        metadata=metadata,
                        chunk_id=ids[i]
                    )
                    results.append(result)
            
            elapsed = time.time() - start_time
            logger.info(f"Search completed in {elapsed:.3f}s. Found {len(results)} results.")
            
            return results
            
        except Exception as e:
            logger.error(f"Search failed: {str(e)}")
            # Return empty list on failure rather than crashing app
            return []
        
# Import keyword search engine
from .keyword_search import KeywordSearchEngine

# ============================================================================
# HYBRID SEARCH ENGINE CLASS
# ============================================================================
class HybridSearchEngine:
    """
    Combines Vector Search (meaning) with Keyword Search (precision).
    """
    def __init__(self, collection_name: str = "DocumentChunk"):
        # 1. Initialize both search engines
        self.vector_engine = VectorSearchEngine(collection_name)
        self.keyword_engine = KeywordSearchEngine()
        
    def search(self, query: str, limit: int = 5, alpha: float = 0.7) -> List[SearchResult]:
        """
        Execute a hybrid search.
        
        Args:
            query (str): The search query
            limit (int): Number of final results
            alpha (float): Weight for vector score (1-alpha is for keyword)
        """
        # 2. Fetch 'candidates' from a broader vector search (k*2)
        #    This gives us a good base of semantically related docs to re-rank
        vector_results = self.vector_engine.search(query, limit=limit*2)
        
        # 3. Convert SearchResults back to simple dicts for the keyword engine
        candidates = []
        for res in vector_results:
            candidates.append({
                "text": res.text,
                "metadata": res.metadata,
                "id": res.chunk_id,
                "vector_score": res.score
            })
            
        # 4. Apply Keyword Scoring to the candidates
        keyword_results = self.keyword_engine.search(query, candidates, limit=len(candidates))
        
        # 5. Fuse the scores
        final_results = []
        logger.info(f"Fusing scores for {len(keyword_results)} candidates with alpha={alpha}")
        
        for i, kr in enumerate(keyword_results):
            # Combined Score = (Alpha * Vector) + ((1-Alpha) * Keyword)
            v_score = kr.get('vector_score', 0)
            k_score = kr.get('keyword_score', 0)
            fused_score = (alpha * v_score) + ((1.0 - alpha) * k_score)
            
            if i == 0:
                logger.info(f"🏆 Top Candidate Match: Vector={v_score:.4f}, Keyword={k_score:.4f}, Total={fused_score:.4f}")
            
            final_results.append(SearchResult(
                text=kr['text'],
                score=fused_score,
                metadata=kr['metadata'],
                chunk_id=kr['id']
            ))
            
        # 6. Sort by fused score and return the requested limit
        final_results.sort(key=lambda x: x.score, reverse=True)
        return final_results[:limit]

# ============================================================================
# MAIN EXECUTION (TESTING)
# ============================================================================
if __name__ == "__main__":
    """
    Test the search engine with a sample query
    """
    engine = VectorSearchEngine()
    
    # Test query
    query = "What is the remote work policy?"
    
    # Run search
    results = engine.search(query, limit=3)
    
    # Print results
    print(f"\nQUERY: {query}")
    print("-" * 50)
    for i, res in enumerate(results):
        print(f"RESULT {i+1} (Score: {res.score:.4f}):")
        print(f"Text: {res.text[:100]}...") # Print first 100 chars
        print(f"Source: {res.metadata.get('filename', 'Unknown')}")
        print("-" * 50)
