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
# Base Model (Flan-T5) - Small and handles LoRA
LLM_MODEL_NAME = "google/flan-t5-base"
MAX_GENERATION_LENGTH = 300

# NEW: Upgrade Model (Phi-3 Mini GGUF) - High Intelligence
PHI3_MODEL_NAME = "Phi-3-mini-4k-instruct-q4.gguf"
PHI3_MODEL_PATH = MODELS_DIR / PHI3_MODEL_NAME

# Default RAG prompt template (Flan-T5)
RAG_PROMPT_TEMPLATE = """Use the following context to answer the question. If the answer is not directly in the context, use your best judgment to synthesize a relevant response based on the likely meaning.

Context:
{context}

Question:
{query}

Answer:"""

# Phi-3 Specific Prompting (Instruct Format)
PHI3_SYSTEM_PROMPT = "You are an expert AI Research Assistant. Provide technical, accurate, and concise answers based on the provided scientific context."

PHI3_RAG_PROMPT = """<|system|>
{system_prompt}<|end|>
<|user|>
Technical Context:
{context}

Question:
{query}<|end|>
<|assistant|>
"""

PHI3_PURE_PROMPT = """<|system|>
{system_prompt}<|end|>
<|user|>
{query}<|end|>
<|assistant|>
"""

# Specialized RAG prompt for LoRA model (T5 Only)
SPECIALIZED_RAG_PROMPT = """You are an expert Research Assistant. Provide a detailed, technical explanation based on the context below. If the context is partial, synthesize the best possible answer using your training.

Technical Context:
{context}

Scientific Query:
{query}

Technical Explanation:"""

# ============================================================================
# ARXIV DATA FETCHING CONFIGURATION
# ============================================================================
# Search query for ArXiv API
# 'cat:cs.LG OR cat:cs.AI' covers Machine Learning and Artificial Intelligence
ARXIV_SEARCH_QUERY = "cat:cs.LG OR cat:cs.AI"

# Maximum number of results to fetch to avoid overwhelming the system
MAX_ARXIV_RESULTS = 250

# ============================================================================
# FILE NAMING CONVENTIONS
# ============================================================================
# Suffix for processed chunk files
# Defines the standard extension for chunked data files
CHUNKS_FILE_SUFFIX = "_chunks.jsonl"

# Suffix for metadata files
# Defines the standard extension for metadata sidecar files
METADATA_FILE_SUFFIX = "_metadata.json"

# ============================================================================
# SYNTHETIC DATA GENERATION CONFIG
# ============================================================================
# Path to save generated synthetic questions
SYNTHETIC_DATA_PATH = DATA_DIR / "processed" / "synthetic_dataset.jsonl"

# Prompt for generating questions from context
# This tells the LLM to act as a scientific examiner
QUESTION_GEN_PROMPT = """Based on the technical abstract below, generate one specific and challenging scientific question that can be answered using only the information in the text. 

Text:
{context}

Question:"""
# Create all necessary directories if they don't already exist
# This prevents errors when trying to save data to non-existent directories
# We iterate through the list of directory paths defined above
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, MODELS_DIR, CHROMA_DB_DIR]:
    # .mkdir creates the directory
    # parents=True means create any missing parent directories
    # exist_ok=True means do not raise an error if the directory already exists
    directory.mkdir(parents=True, exist_ok=True)
