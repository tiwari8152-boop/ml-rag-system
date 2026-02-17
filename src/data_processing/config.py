# ============================================================================
# Configuration Module for Data Processing Pipeline
# ============================================================================
# Purpose: Define all configuration constants and paths used throughout
#          the data processing pipeline in one central location
# Benefits: Easy to modify paths and settings without changing source code
# ============================================================================

# Import standard library modules for path handling
# Pathlib is an object-oriented filesystem path library
from pathlib import Path

# ============================================================================
# PROJECT ROOT DIRECTORY PATHS
# ============================================================================
# Get the absolute path to the project root directory using the current file's location
# __file__ gives the path to config.py
# .parent gives 'data_processing'
# .parent gives 'src'
# .parent gives 'ml-rag-system' (Project Root)
PROJECT_ROOT = Path(__file__).parent.parent.parent.parent

# Define the data directory path - this is where all data will be stored
# It will be located at 'ml-rag-system/data'
DATA_DIR = PROJECT_ROOT / "data"

# Define raw data directory - stores original unprocessed documents
# It will be located at 'ml-rag-system/data/raw'
RAW_DATA_DIR = DATA_DIR / "raw"

# Define processed data directory - stores cleaned and chunked documents
# It will be located at 'ml-rag-system/data/processed'
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Define embeddings directory - stores generated embedding vectors
# It will be located at 'ml-rag-system/data/embeddings'
EMBEDDINGS_DIR = DATA_DIR / "embeddings"

# Define documents directory - stores document files
# It will be located at 'ml-rag-system/data/documents'
DOCUMENTS_DIR = DATA_DIR / "documents"

# Define project internal directory for self-contained assets
PROJECT_DIR = Path(__file__).resolve().parent.parent.parent
MODELS_DIR = PROJECT_DIR / "models"

# Define ChromaDB directory - stores the ChromaDB vector database files
# It will be located at 'ml-rag-system/data/chromadb'
CHROMA_DB_DIR = DATA_DIR / "chromadb"

# ============================================================================
# DATA PROCESSING CONFIGURATION
# ============================================================================
# Maximum length of each text chunk in tokens (approximate)
# Smaller chunks = more precise retrieval but more documents to process
# Larger chunks = less documents but potentially less precise
MAX_CHUNK_LENGTH = 1000

# Number of tokens to overlap between consecutive chunks
# Overlap helps ensure important information isn't lost at chunk boundaries
# Example: If chunk 1 ends with "The cat", and chunk 2 starts with "sat on mat",
# overlap ensures context is preserved across the break.
CHUNK_OVERLAP = 100

# ============================================================================
# DATASET CONFIGURATION
# ============================================================================
# Number of documents to download for initial setup (smaller for testing)
# We limit this to avoid long download times during development
SAMPLE_DOCUMENTS_COUNT = 100

# URL to Wikipedia dump or other data source (can be customized later)
# This acts as a fallback or primary source for external data
DATA_SOURCE_URL = "https://dumps.wikimedia.org/enwiki/latest/"

# ============================================================================
# EMBEDDINGS CONFIGURATION
# ============================================================================
# Name of the pre-trained sentence transformer model to use for embeddings
# This model is small, fast, and effective for semantic search
# 'all-MiniLM-L6-v2' maps sentences & paragraphs to a 384 dimensional dense vector space
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# Dimension size of generated embeddings (output size of the embedding model)
# This must match the vector size expected by the Vector DB
EMBEDDING_DIMENSION = 384

# ============================================================================
# LLM GENERATION CONFIGURATION
# ============================================================================
# Model name for local text generation
# 'google/flan-t5-base' is a free, instruction-tuned model that runs well on CPU
LLM_MODEL_NAME = "google/flan-t5-base"

# Maximum length of the generated response
MAX_GENERATION_LENGTH = 150

# Default RAG prompt template
# This template instructs the LLM to use the provided context to answer the query
RAG_PROMPT_TEMPLATE = """Answer the question based strictly on the provided context. If the answer is not in the context, say you don't know.

Context:
{context}

Question:
{query}

Answer:"""

# ============================================================================
# ARXIV DATA FETCHING CONFIGURATION
# ============================================================================
# Search query for ArXiv API
# 'cat:cs.LG OR cat:cs.AI' covers Machine Learning and Artificial Intelligence
ARXIV_SEARCH_QUERY = "cat:cs.LG OR cat:cs.AI"

# Maximum number of results to fetch to avoid overwhelming the system
MAX_ARXIV_RESULTS = 50

# ============================================================================
# FILE NAMING CONVENTIONS
# ============================================================================
# Suffix for processed chunk files
# Defines the standard extension for chunked data files
CHUNKS_FILE_SUFFIX = "_chunks.jsonl"

# Suffix for metadata files
# Defines the standard extension for metadata sidecar files
METADATA_FILE_SUFFIX = "_metadata.json"

# Suffix for embedding files
# Defines the standard extension for numpy embedding files
EMBEDDINGS_FILE_SUFFIX = "_embeddings.npy"

# ============================================================================
# ENSURE DIRECTORIES EXIST
# ============================================================================
# Create all necessary directories if they don't already exist
# This prevents errors when trying to save data to non-existent directories
# We iterate through the list of directory paths defined above
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, EMBEDDINGS_DIR, DOCUMENTS_DIR, MODELS_DIR, CHROMA_DB_DIR]:
    # .mkdir creates the directory
    # parents=True means create any missing parent directories
    # exist_ok=True means do not raise an error if the directory already exists
    directory.mkdir(parents=True, exist_ok=True)
