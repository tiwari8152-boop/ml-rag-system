# ============================================================================
# Document Processing Module - Chunking & Text Processing Utilities
# ============================================================================
# Purpose: Handle loading, parsing, and chunking of documents into smaller,
#          manageable pieces suitable for embedding and retrieval
# Key Functions:
#   - Load various document formats (PDF, TXT, Markdown)
#   - Split large documents into semantic chunks
#   - Preserve metadata and document structure
# ============================================================================

# Import JSON library for reading/writing structured data
# Used for parsing JSON files and creating metadata dictionaries
import json
# Import OS utilities for file operations
# Used for file system interactions
import os
# Import pathlib for cross-platform path handling
# Provides an object-oriented interface for filesystem paths
from pathlib import Path
# Import logging for debugging and progress tracking
# Essential for monitoring the pipeline in production
import logging
# Import Type hints for better code documentation
# Helps with code readability and IDE support
from typing import List, Dict, Tuple, Optional

# Import configuration constants from the config module
# These control how documents are processed and where they are stored
from .config import (
    CHUNK_OVERLAP,          # Number of overlapping tokens between chunks
    MAX_CHUNK_LENGTH,       # Maximum length of each chunk
    PROCESSED_DATA_DIR,     # Directory to store processed chunks
    RAW_DATA_DIR,          # Directory containing raw documents
)

# ============================================================================
# SETUP LOGGING
# ============================================================================
# Create a logger to track document processing steps
# Logger name is typically the module name for tracking which module produced which log
logging.basicConfig(
    level=logging.INFO,  # Set logging level to INFO (shows INFO, WARNING, ERROR)
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'  # Format of log messages
)
logger = logging.getLogger(__name__)  # Get logger for this module


# ============================================================================
# DOCUMENT LOADER CLASS
# ============================================================================
class DocumentLoader:
    """
    Purpose: Load documents from various file formats and extract text content
    
    Supported Formats:
        - Plain text (.txt)
        - Markdown (.md)
        - JSON files (.json)
    
    Methods:
        - load_text_file(): Load and return content from text files
        - load_markdown_file(): Load and return content from markdown files
        - load_json_file(): Load and return content from JSON files
        - load_directory(): Load all documents from a directory
    """
    
    def __init__(self, raw_data_dir: Path = RAW_DATA_DIR):
        """
        Initialize the DocumentLoader with a path to raw data directory
        
        Args:
            raw_data_dir (Path): Directory containing raw document files
        """
        # Store the directory path for later use in loading methods
        self.raw_data_dir = Path(raw_data_dir)
        # Log that loader has been initialized so we can trace execution
        logger.info(f"DocumentLoader initialized with directory: {self.raw_data_dir}")
    
    def load_text_file(self, file_path: Path) -> Tuple[str, Dict]:
        """
        Load content from a plain text file
        
        Args:
            file_path (Path): Path to the text file
            
        Returns:
            Tuple containing:
                - content (str): The text content of the file
                - metadata (Dict): Metadata about the document (name, path, type)
        """
        # Try to read the file, catching any errors that might occur (e.g., file not found)
        try:
            # Open file in read mode ('r') with UTF-8 encoding to handle special characters
            with open(file_path, 'r', encoding='utf-8') as f:
                # Read entire file content into memory as a single string
                content = f.read()
            
            # Create metadata dictionary with document information
            # This metadata will travel with the document chunks through the pipeline
            metadata = {
                'source': str(file_path),              # Full path to original file for tracing
                'filename': file_path.name,             # Just the filename for display
                'file_type': 'text',                    # Document type identifier
                'file_size_bytes': file_path.stat().st_size,  # File size in bytes for stats
            }
            
            # Log successful file loading for monitoring
            logger.info(f"Successfully loaded text file: {file_path.name}")
            
            # Return both content and metadata as a tuple
            return content, metadata
            
        except Exception as e:
            # Log any errors that occur during file reading
            # This prevents the pipeline from crashing on a single bad file
            logger.error(f"Error loading text file {file_path}: {str(e)}")
            # Return empty content and empty metadata if error occurs
            return "", {}
    
    def load_markdown_file(self, file_path: Path) -> Tuple[str, Dict]:
        """
        Load content from a markdown file
        
        Note: Currently, this has the same implementation as load_text_file
        In future, could add markdown-specific parsing (e.g., extract headers, code blocks)
        
        Args:
            file_path (Path): Path to the markdown file
            
        Returns:
            Tuple containing document content and metadata
        """
        # Try to read the file, catching any errors
        try:
            # Open file in read mode with UTF-8 encoding
            with open(file_path, 'r', encoding='utf-8') as f:
                # Read entire file content into string
                content = f.read()
            
            # Create metadata dictionary specifically for markdown documents
            metadata = {
                'source': str(file_path),              # Full path to file
                'filename': file_path.name,             # Filename only
                'file_type': 'markdown',                # Mark as markdown document
                'file_size_bytes': file_path.stat().st_size,  # File size
            }
            
            # Log successful loading
            logger.info(f"Successfully loaded markdown file: {file_path.name}")
            
            # Return content and metadata tuple
            return content, metadata
            
        except Exception as e:
            # Log any errors to standard error output via logger
            logger.error(f"Error loading markdown file {file_path}: {str(e)}")
            # Return empty values if error occurs to allow pipeline to continue
            return "", {}
    
    def load_json_file(self, file_path: Path) -> Tuple[str, Dict]:
        """
        Load content from a JSON file and extract text content
        
        Assumes JSON file has a 'text' or 'content' field
        
        Args:
            file_path (Path): Path to the JSON file
            
        Returns:
            Tuple containing extracted text content and metadata
        """
        # Try to read and parse JSON file
        try:
            # Open file in read mode
            with open(file_path, 'r', encoding='utf-8') as f:
                # Parse JSON content into Python dictionary using standard json library
                json_data = json.load(f)
            
            # Try to extract text content from common field names
            # Check 'text' field first, then 'content', then 'body'
            # This makes the loader flexible to different JSON schemas
            content = json_data.get('text') or json_data.get('content') or json_data.get('body') or ""
            
            # Create metadata dictionary with JSON metadata
            metadata = {
                'source': str(file_path),              # Full file path
                'filename': file_path.name,             # Filename
                'file_type': 'json',                    # Document type
                'file_size_bytes': file_path.stat().st_size,  # Size in bytes
                # Store any additional metadata from JSON file that isn't the main text
                # This preserves context like authors, dates, tags etc.
                'json_metadata': {k: v for k, v in json_data.items() if k not in ['text', 'content', 'body']},
            }
            
            # Log successful loading
            logger.info(f"Successfully loaded JSON file: {file_path.name}")
            
            # Return content (converted to string to be safe) and metadata
            return str(content), metadata
            
        except Exception as e:
            # Log any errors during JSON parsing (e.g. malformed JSON)
            logger.error(f"Error loading JSON file {file_path}: {str(e)}")
            # Return empty values on error
            return "", {}
    
    def load_directory(self, directory: Optional[Path] = None) -> List[Tuple[str, Dict]]:
        """
        Load all documents from a directory
        
        Args:
            directory (Path): Directory to load from. If None, uses self.raw_data_dir
            
        Returns:
            List of tuples, each containing (document_content, metadata)
        """
        # Use provided directory or default to self.raw_data_dir if none provided
        directory = Path(directory) if directory else self.raw_data_dir
        
        # Check if directory exists before reading
        if not directory.exists():
            # Log warning if directory doesn't exist
            logger.warning(f"Directory does not exist: {directory}")
            # Return empty list, nothing to load
            return []
        
        # Initialize empty list to store documents
        documents = []
        
        # Iterate through all files in the directory using pathlib's glob
        for file_path in directory.glob('*'):
            # Skip directories, only process files
            if file_path.is_dir():
                continue
            
            # Determine file type based on extension
            if file_path.suffix.lower() == '.txt':
                # Load as text file using helper method
                content, metadata = self.load_text_file(file_path)
            elif file_path.suffix.lower() == '.md':
                # Load as markdown file using helper method
                content, metadata = self.load_markdown_file(file_path)
            elif file_path.suffix.lower() == '.json':
                # Load as JSON file using helper method
                content, metadata = self.load_json_file(file_path)
            else:
                # Skip unsupported file types and log debug message
                logger.debug(f"Skipping unsupported file type: {file_path.suffix}")
                continue
            
            # Only add document if content exists (ignore empty files/failed loads)
            if content:
                # Append (content, metadata) tuple to documents list
                documents.append((content, metadata))
        
        # Log summary of loaded documents
        logger.info(f"Loaded {len(documents)} documents from {directory}")
        
        # Return list of all successfully loaded documents
        return documents


# ============================================================================
# DOCUMENT CHUNKER CLASS
# ============================================================================
class DocumentChunker:
    """
    Purpose: Split long documents into smaller, overlapping chunks
    
    Why Chunking:
        - Large documents can't fit in embedding models (token limits)
        - Smaller chunks = more precise semantic search results
        - Overlapping chunks prevent important info loss at boundaries
    
    Methods:
        - chunk_text(): Split text into semantic chunks with overlap
        - chunk_documents(): Process multiple documents
    """
    
    def __init__(self, chunk_length: int = MAX_CHUNK_LENGTH, overlap: int = CHUNK_OVERLAP):
        """
        Initialize the DocumentChunker with chunk size and overlap parameters
        
        Args:
            chunk_length (int): Maximum length of each chunk in tokens (approximate)
            overlap (int): Number of tokens to overlap between chunks
        """
        # Store chunk size configuration
        self.chunk_length = chunk_length
        # Store overlap size configuration
        self.overlap = overlap
        # Log initialization parameters for debugging
        logger.info(f"DocumentChunker initialized: chunk_length={chunk_length}, overlap={overlap}")
    
    def chunk_text(self, text: str, max_length: int = None, overlap: int = None) -> List[str]:
        """
        Split a text into chunks with specified overlap
        
        Algorithm:
            1. Split text into fixed-size chunks of max_length characters
            2. Calculate overlap between consecutive chunks
            3. Ensure next chunk starts with overlap from previous chunk
        
        Args:
            text (str): The text to chunk
            max_length (int): Override default max chunk length (in characters)
            overlap (int): Override default overlap (in characters)
            
        Returns:
            List of text chunks
        """
        # Use provided parameters or fall back to instance defaults
        max_length = max_length or self.chunk_length
        overlap = overlap or self.overlap
        
        # Ensure overlap is small enough to avoid infinite loops
        # Overlap should not be larger than max_length
        if overlap >= max_length:
            # Cap overlap at 80% of max_length to prevent infinite loops and issues
            overlap = int(max_length * 0.8)
            # Log warning about automatic adjustment
            logger.warning(f"Overlap too large, capped at {overlap}")
        
        # Handle empty text case
        if not text or not text.strip():
            # Return empty list if text is empty or whitespace only
            return []
        
        # Initialize empty list to store chunks
        chunks = []
        # Initialize starting position for chunking
        start_idx = 0
        
        # Continue until entire text is processed
        while start_idx < len(text):
            # Calculate end position of current chunk
            # Ensure we don't exceed text length
            end_idx = min(start_idx + max_length, len(text))
            
            # Extract chunk from text using slicing
            chunk = text[start_idx:end_idx]
            
            # Add chunk to list only if it's not empty string
            if chunk.strip():
                chunks.append(chunk)
            
            # If we've reached the end of text, break loop to avoid processing same text or errors
            if end_idx >= len(text):
                break
            
            # Move start position forward for next chunk
            # Move by (max_length - overlap) so next chunk has overlap with current
            # This means: next_start = current_end - overlap
            start_idx = end_idx - overlap
        
        # Log chunking summary
        logger.info(f"Split text into {len(chunks)} chunks (avg length: {len(text)//len(chunks) if chunks else 0})")
        
        # Return list of all generated chunks
        return chunks
    
    def chunk_documents(self, documents: List[Tuple[str, Dict]]) -> List[Dict]:
        """
        Process multiple documents and convert each into chunks with metadata
        
        Args:
            documents (List[Tuple[str, Dict]]): List of (content, metadata) tuples
            
        Returns:
            List of dictionaries, each representing a chunk with metadata
        """
        # Initialize list to store all chunks from all documents
        all_chunks = []
        
        # Iterate through each document in the input list
        for doc_idx, (content, metadata) in enumerate(documents):
            # Log progress so we know where we are in processing
            logger.info(f"Chunking document {doc_idx + 1}/{len(documents)}: {metadata.get('filename', 'unknown')}")
            
            # Split document content into chunks using helper method
            chunks = self.chunk_text(content)
            
            # Process each chunk to add metadata and structure
            for chunk_idx, chunk_text in enumerate(chunks):
                # Create a dictionary for this chunk containing content and metadata
                # This creates the final schema used for indexing
                chunk_dict = {
                    'chunk_id': f"{metadata.get('filename', 'doc')}_{chunk_idx}",  # Unique ID for chunk for DB key
                    'text': chunk_text,                  # The actual chunk text content
                    'chunk_index': chunk_idx,            # Position of chunk in original document
                    'total_chunks': len(chunks),         # Total chunks from this document context
                    'document_metadata': metadata,       # Original document metadata (source, title etc)
                    'chunk_length': len(chunk_text),     # Length of this chunk in characters
                }
                
                # Add chunk dictionary to all_chunks list
                all_chunks.append(chunk_dict)
        
        # Log summary of all chunks created across all documents
        logger.info(f"Created total {len(all_chunks)} chunks from {len(documents)} documents")
        
        # Return list of all chunk dictionaries
        return all_chunks


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================
def save_chunks_to_jsonl(chunks: List[Dict], output_file: Path) -> None:
    """
    Save chunks to a JSONL (JSON Lines) file
    
    JSONL Format:
        - Each line is a valid JSON object
        - One JSON object per line
        - Easy to stream and process large files
    
    Args:
        chunks (List[Dict]): List of chunk dictionaries to save
        output_file (Path): Path where to save the JSONL file
    """
    # Log saving operation start
    logger.info(f"Saving {len(chunks)} chunks to {output_file}")
    
    try:
        # Open output file in write mode ('w') with UTF-8 encoding
        with open(output_file, 'w', encoding='utf-8') as f:
            # Iterate through each chunk in the list
            for chunk in chunks:
                # Convert chunk dictionary to JSON string
                # ensure_ascii=False ensures non-ASCII characters are written correctly
                json_line = json.dumps(chunk, ensure_ascii=False)
                # Write JSON string to file followed by newline character
                # This creates the JSONL format
                f.write(json_line + '\n')
        
        # Log successful save completion
        logger.info(f"Successfully saved chunks to {output_file}")
        
    except Exception as e:
        # Log any errors during saving
        logger.error(f"Error saving chunks: {str(e)}")
        # Re-raise exception so caller knows about error and can handle it
        raise
