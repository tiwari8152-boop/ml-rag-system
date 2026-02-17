# ============================================================================
# ChromaDB Client Management Module
# ============================================================================
# Purpose: Handle connection to ChromaDB Vector Database and manage collections
# This module:
#   1. Connects to ChromaDB (persistent local storage)
#   2. Defines the data collection
#   3. Provides utility methods for client functionality
# Note: Replaces weaviate_client.py for Windows compatibility
# ============================================================================

# Import typing for type hinting
from typing import Optional
# Import logging for tracking operations and errors
import logging
# Import os for environment variable handling
import os

# Import ChromaDB client library
import chromadb

# ============================================================================
# SETUP LOGGING
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# CHROMADB CLIENT MANAGER CLASS
# ============================================================================
class ChromaClientManager:
    """
    Manages the connection and collections for ChromaDB Vector DB.
    
    Attributes:
        client (chromadb.PersistentClient): The active ChromaDB client instance
        collection_name (str): Name of the collection to store documents
        collection: The active ChromaDB collection
    """
    
    def __init__(self, collection_name: str = "DocumentChunk"):
        """
        Initialize the ChromaDB client manager.
        
        Args:
            collection_name (str): Name of the collection to use (default: "DocumentChunk")
        """
        self.client: Optional[chromadb.ClientAPI] = None
        self.collection_name = collection_name
        self.collection = None
        
    def connect(self):
        """
        Establish a connection to ChromaDB.
        Uses PersistentClient for local storage that persists across runs.
        """
        try:
            # Check if already connected to avoid reconnecting
            if self.client is not None:
                logger.info("Client already connected.")
                return

            # Import the ChromaDB directory path from config
            from src.data_processing.config import CHROMA_DB_DIR

            logger.info(f"Connecting to ChromaDB (storage: {CHROMA_DB_DIR})...")
            
            # Create a persistent client that stores data on disk
            # This works on all platforms including Windows
            self.client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))
            
            logger.info("Successfully connected to ChromaDB.")
            
        except Exception as e:
            # Log connection failure
            logger.error(f"Failed to connect to ChromaDB: {str(e)}")
            raise

    def create_schema(self, force_recreate: bool = False):
        """
        Create or get the collection in ChromaDB.
        
        Args:
            force_recreate (bool): If True, delete existing collection before creating
        """
        # Ensure we are connected
        if not self.client:
            self.connect()
            
        try:
            if force_recreate:
                # Delete existing collection if it exists
                try:
                    logger.info(f"Deleting existing collection: {self.collection_name}...")
                    self.client.delete_collection(name=self.collection_name)
                except Exception:
                    # Collection doesn't exist, that's fine
                    pass
                
                # Create a fresh collection
                logger.info(f"Creating collection: {self.collection_name}...")
                self.collection = self.client.create_collection(
                    name=self.collection_name,
                    metadata={"hnsw:space": "cosine"}  # Use cosine similarity
                )
                logger.info(f"Collection {self.collection_name} created successfully.")
            else:
                # Get or create the collection
                self.collection = self.client.get_or_create_collection(
                    name=self.collection_name,
                    metadata={"hnsw:space": "cosine"}  # Use cosine similarity
                )
                logger.info(f"Collection {self.collection_name} ready.")
                
        except Exception as e:
            # Log schema creation error
            logger.error(f"Error managing collection: {str(e)}")
            raise

    def get_collection(self):
        """
        Get the active collection, connecting and creating schema if needed.
        
        Returns:
            The ChromaDB collection object
        """
        if self.collection is None:
            self.connect()
            self.create_schema()
        return self.collection

    def close(self):
        """
        Close the connection to ChromaDB.
        ChromaDB PersistentClient handles cleanup automatically,
        but we reset references for consistency.
        """
        if self.client:
            logger.info("ChromaDB connection closed.")
            self.client = None
            self.collection = None

# ============================================================================
# MAIN EXECUTION (TESTING)
# ============================================================================
if __name__ == "__main__":
    """
    Test the ChromaClientManager connection and collection creation
    """
    manager = ChromaClientManager()
    try:
        manager.connect()
        manager.create_schema(force_recreate=True)
        print(f"Collection '{manager.collection_name}' is ready.")
    finally:
        manager.close()
