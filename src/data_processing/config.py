# ============================================================================
# Configuration Module for Data Processing Pipeline
# ============================================================================
# Purpose: Define all configuration constants and paths used throughout
#          the data processing pipeline in one central location
# Benefits: Easy to modify paths and settings without changing source code
# ============================================================================

# Import standard library modules for path handling
from pathlib import Path

# ============================================================================
# PROJECT ROOT DIRECTORY PATHS
# ============================================================================
# Get the absolute path to the project root directory using the current file's location
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent

# Define the data directory path - this is where all data will be stored
DATA_DIR = PROJECT_ROOT / "data"

# Define raw data directory - stores original unprocessed documents
RAW_DATA_DIR = DATA_DIR / "raw"

# Define processed data directory - stores cleaned and chunked documents
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Define embeddings directory - stores generated embedding vectors
EMBEDDINGS_DIR = DATA_DIR / "embeddings"

# Define documents directory - stores document files
DOCUMENTS_DIR = DATA_DIR / "documents"

# Define models directory - stores trained models and checkpoints
MODELS_DIR = PROJECT_ROOT / "models"

# ============================================================================
# DATA PROCESSING CONFIGURATION
# ============================================================================
# Maximum length of each text chunk in tokens (approximate)
# Smaller chunks = more precise retrieval but more documents to process
# Larger chunks = less documents but potentially less precise
MAX_CHUNK_LENGTH = 1000

# Number of tokens to overlap between consecutive chunks
# Overlap helps ensure important information isn't lost at chunk boundaries
CHUNK_OVERLAP = 100

# ============================================================================
# DATASET CONFIGURATION
# ============================================================================
# Number of documents to download for initial setup (smaller for testing)
SAMPLE_DOCUMENTS_COUNT = 100

# URL to Wikipedia dump or other data source (can be customized later)
DATA_SOURCE_URL = "https://dumps.wikimedia.org/enwiki/latest/"

# ============================================================================
# EMBEDDINGS CONFIGURATION
# ============================================================================
# Name of the pre-trained sentence transformer model to use for embeddings
# This model is small, fast, and effective for semantic search
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# Dimension size of generated embeddings (output size of the embedding model)
EMBEDDING_DIMENSION = 384

# ============================================================================
# FILE NAMING CONVENTIONS
# ============================================================================
# Suffix for processed chunk files
CHUNKS_FILE_SUFFIX = "_chunks.jsonl"

# Suffix for metadata files
METADATA_FILE_SUFFIX = "_metadata.json"

# Suffix for embedding files
EMBEDDINGS_FILE_SUFFIX = "_embeddings.npy"

# ============================================================================
# ENSURE DIRECTORIES EXIST
# ============================================================================
# Create all necessary directories if they don't already exist
# This prevents errors when trying to save data to non-existent directories
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, EMBEDDINGS_DIR, DOCUMENTS_DIR, MODELS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)
