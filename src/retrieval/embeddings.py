# ============================================================================
# Embedding Generation Module
# ============================================================================
# Purpose: Convert text chunks into vector embeddings using a pre-trained model
# This module:
#   1. Loads the specified SentenceTransformer model
#   2. Generates embeddings for single texts or batches
#   3. Handles CPU/GPU device selection automatically
# ============================================================================

# Import typing for type hinting
from typing import List, Union
# Import logging for tracking operations
import logging
# Import NumPy for efficient array manipulation
import numpy as np
# Import PyTorch for deep learning operations
import torch
# Import SentenceTransformers for easy embedding generation
from sentence_transformers import SentenceTransformer

# Import configuration constants
from src.data_processing.config import (
    EMBEDDING_MODEL_NAME,  # Name of the model to load
    EMBEDDINGS_DIR,        # Directory to save embeddings (if needed)
    MODELS_DIR             # Directory to store local models
)

# ============================================================================
# SETUP LOGGING
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# EMBEDDING GENERATOR CLASS
# ============================================================================
class EmbeddingGenerator:
    """
    Wrapper class for SentenceTransformers to generate vector embeddings.
    
    Attributes:
        model_name (str): Name of the model to use
        device (str): Device to run the model on ('cuda' or 'cpu')
        model (SentenceTransformer): The loaded model instance
    """
    
    def __init__(self, model_name: str = EMBEDDING_MODEL_NAME):
        """
        Initialize the EmbeddingGenerator.
        
        Args:
            model_name (str): Name of the HuggingFace model to load
        """
        self.model_name = model_name
        
        # Determine the best available device for computation
        # Use CUDA if available, otherwise fallback to CPU
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"Embedding generator initialized on device: {self.device}")
        
        try:
            # Load the pre-trained SentenceTransformer model
            # This downloads the model to the local models folder if not already cached
            logger.info(f"Loading embedding model: {self.model_name} into {MODELS_DIR}...")
            self.model = SentenceTransformer(
                self.model_name, 
                device=self.device,
                cache_folder=str(MODELS_DIR)
            )
            logger.info("Model loaded successfully.")
            
        except Exception as e:
            # Log critical error if model loading fails
            logger.critical(f"Failed to load embedding model: {str(e)}")
            raise
            
    def generate_embeddings(self, texts: Union[str, List[str]]) -> np.ndarray:
        """
        Generate embeddings for a single string or a list of strings.
        
        Args:
            texts (Union[str, List[str]]): Input text(s) to embed
            
        Returns:
            np.ndarray: Matrix of embeddings (shape: [num_texts, embedding_dim])
        """
        # Handle empty input case
        if not texts:
            logger.warning("Empty input provided for embedding generation.")
            return np.array([])
            
        # Ensure input is a list for consistent processing
        if isinstance(texts, str):
            texts = [texts]
            
        try:
            # log that we are starting generation
            # logger.debug(f"Generating embeddings for {len(texts)} texts...")
            
            # Generate embeddings using the model
            # convert_to_numpy=True ensures we get a standard numpy array back
            # normalize_embeddings=True might be useful for cosine similarity, 
            # but usually Weaviate handles normalization or metric selection.
            # We'll stick to raw embeddings for now unless specified.
            embeddings = self.model.encode(
                texts,
                batch_size=32,          # Process 32 texts at a time
                show_progress_bar=False, # cleaner logs
                convert_to_numpy=True,   # Return np.ndarray
                normalize_embeddings=False # Return raw vectors
            )
            
            # Return the generated embeddings
            return embeddings
            
        except Exception as e:
            # Log error during generation
            logger.error(f"Error generating embeddings: {str(e)}")
            # Return empty array on error
            return np.array([])

# ============================================================================
# MAIN EXECUTION (TESTING)
# ============================================================================
if __name__ == "__main__":
    """
    Test the EmbeddingGenerator when run directly
    """
    # Initialize generator
    generator = EmbeddingGenerator()
    
    # Test texts
    test_texts = ["This is a test sentence.", "This is another sentence."]
    
    # Generate embeddings
    embeddings = generator.generate_embeddings(test_texts)
    
    # Print results
    print(f"Generated embeddings shape: {embeddings.shape}")
    print(f"First embedding vector (first 5 dims): {embeddings[0][:5]}")
