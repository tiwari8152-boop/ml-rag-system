# ============================================================================
# Data Processing Module
# ============================================================================
# This module handles all data preparation tasks:
# - Loading documents from various formats
# - Chunking documents into manageable pieces
# - Generating sample data for development
# - Running the complete data preparation pipeline
# ============================================================================

# Import main functions and classes for easy access
from .config import (               # Configuration constants
    PROJECT_ROOT,                   # Root project directory
    DATA_DIR,                       # Main data directory
    RAW_DATA_DIR,                   # Directory for raw documents
    PROCESSED_DATA_DIR,             # Directory for processed chunks
    EMBEDDINGS_DIR,                 # Directory for embeddings
    DOCUMENTS_DIR,                  # Directory for document files
    MODELS_DIR,                     # Directory for trained models
)

from .loader import (               # Document loading and chunking
    DocumentLoader,                 # Class to load documents
    DocumentChunker,                # Class to chunk documents
    save_chunks_to_jsonl,           # Utility to save chunks
)

from .sample_data import (          # Sample data generation
    create_sample_documents,        # Create sample documents for development
)

from .pipeline import (             # Main pipeline orchestration
    prepare_data,                   # Main data preparation function
    perform_eda,                    # Exploratory data analysis function
)

# Define what gets exported when using "from data_processing import *"
__all__ = [
    # Configuration exports
    'PROJECT_ROOT',
    'DATA_DIR',
    'RAW_DATA_DIR',
    'PROCESSED_DATA_DIR',
    'EMBEDDINGS_DIR',
    'DOCUMENTS_DIR',
    'MODELS_DIR',
    
    # Loader exports
    'DocumentLoader',
    'DocumentChunker',
    'save_chunks_to_jsonl',
    
    # Sample data exports
    'create_sample_documents',
    
    # Pipeline exports
    'prepare_data',
    'perform_eda',
]
