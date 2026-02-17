# ============================================================================
# Document Indexing Module
# ============================================================================
# Purpose: Orchestrate the indexing of document chunks into ChromaDB
# This module:
#   1. Reads processed chunks from storage
#   2. Generates vector embeddings for each chunk
#   3. Uploads chunks + embeddings to the Vector Database
# ============================================================================

# Import JSON for reading chunk files
import json
# Import logging for progress tracking
import logging
# Import Path for file handling
from pathlib import Path
# Import typing for type hinting
from typing import List, Dict, Optional

# Import progress bar for user feedback
from tqdm import tqdm

# Import our custom modules
# Configuration constants
from src.data_processing.config import PROCESSED_DATA_DIR
# Embedding generator
from .embeddings import EmbeddingGenerator
# ChromaDB client manager (replaces Weaviate)
from .chroma_client import ChromaClientManager

# ============================================================================
# SETUP LOGGING
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# DOCUMENT INDEXER CLASS
# ============================================================================
class DocumentIndexer:
    """
    Handles the end-to-end process of indexing documents into the vector store.
    """
    
    def __init__(self, collection_name: str = "DocumentChunk"):
        """
        Initialize the indexer with necessary components.
        
        Args:
            collection_name (str): Name of the ChromaDB collection to use
        """
        self.collection_name = collection_name
        
        # Initialize connection manager
        self.client_manager = ChromaClientManager(collection_name)
        
        # Initialize embedding generator
        # This loads the model into memory
        self.embedding_generator = EmbeddingGenerator()
        
    def load_chunks(self, chunks_file: Path) -> List[Dict]:
        """
        Load processed chunks from a JSONL file.
        
        Args:
            chunks_file (Path): Path to the .jsonl file containing chunks
            
        Returns:
            List[Dict]: List of chunk dictionaries
        """
        logger.info(f"Loading chunks from {chunks_file}...")
        chunks = []
        try:
            with open(chunks_file, 'r', encoding='utf-8') as f:
                for line in f:
                    # Parse each line as a JSON object
                    chunks.append(json.loads(line))
            logger.info(f"Loaded {len(chunks)} chunks.")
            return chunks
        except Exception as e:
            logger.error(f"Error loading chunks: {str(e)}")
            raise

    def index_documents(self, chunks_file: Path, batch_size: int = 100):
        """
        Main method to run the indexing process.
        
        Args:
            chunks_file (Path): Path to the chunks file
            batch_size (int): Number of items to process in one batch
        """
        # Connect to ChromaDB
        self.client_manager.connect()
        
        # Ensure collection exists (create if not)
        # force_recreate=True ensures we start fresh for this implementation
        self.client_manager.create_schema(force_recreate=True)
        
        # Get the collection object
        collection = self.client_manager.collection
        
        # Load all chunks into memory
        # For very large datasets, we would stream this instead
        chunks = self.load_chunks(chunks_file)
        
        if not chunks:
            logger.warning("No chunks to index.")
            return

        logger.info(f"Starting indexing of {len(chunks)} chunks with batch size {batch_size}...")
        
        # Track success count
        indexed_count = 0
        
        # Process in batches
        for i in tqdm(range(0, len(chunks), batch_size), desc="Indexing Batches"):
            # Slice the current batch
            batch_chunks = chunks[i : i + batch_size]
            
            # Extract text content for embedding generation
            texts = [chunk['text'] for chunk in batch_chunks]
            
            # Generate embeddings for the batch
            # This returns a numpy array of shape (batch_size, embedding_dim)
            embeddings = self.embedding_generator.generate_embeddings(texts)
            
            # Prepare batch data for ChromaDB
            ids = []
            documents = []
            metadatas = []
            embedding_list = []
            
            for j, chunk in enumerate(batch_chunks):
                # Use chunk_id as the unique ID
                # ChromaDB requires string IDs
                chunk_id = chunk.get('chunk_id', f"chunk_{i+j}")
                ids.append(chunk_id)
                
                # Store the text as the document
                documents.append(chunk['text'])
                
                # Prepare metadata dictionary
                # ChromaDB metadata values must be str, int, float, or bool
                metadata = {
                    "source": chunk['document_metadata'].get('source', ''),
                    "chunk_index": chunk['chunk_index'],
                    # Store complex metadata as JSON string
                    "metadata_json": json.dumps(chunk['document_metadata'])
                }
                metadatas.append(metadata)
                
                # Convert numpy array to list for ChromaDB
                embedding_list.append(embeddings[j].tolist())
            
            # Add batch to collection using ChromaDB's upsert
            # upsert will insert or update if ID already exists
            try:
                collection.upsert(
                    ids=ids,
                    documents=documents,
                    metadatas=metadatas,
                    embeddings=embedding_list
                )
                indexed_count += len(batch_chunks)
            except Exception as e:
                logger.error(f"Error indexing batch starting at {i}: {str(e)}")
                    
        logger.info(f"Indexing completed. {indexed_count}/{len(chunks)} chunks indexed successfully.")
        
        # Close connection
        self.client_manager.close()

# ============================================================================
# MAIN EXECUTION
# ============================================================================
if __name__ == "__main__":
    """
    Run indexing process on the default dataset
    """
    # Define path to the processed chunks file
    chunks_path = PROCESSED_DATA_DIR / 'all_documents_chunks.jsonl'
    
    # Check if file exists
    if chunks_path.exists():
        # Initialize and run indexer
        indexer = DocumentIndexer()
        indexer.index_documents(chunks_path)
    else:
        logger.error(f"Chunks file not found at {chunks_path}. Run data pipeline first.")
