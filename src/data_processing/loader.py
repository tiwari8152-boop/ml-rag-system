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
import json
# Import OS utilities for file operations
import os
# Import pathlib for cross-platform path handling
from pathlib import Path
# Import logging for debugging and progress tracking
import logging
# Import Type hints for better code documentation
from typing import List, Dict, Tuple, Optional

# Import configuration constants from the config module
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
        # Store the directory path for later use
        self.raw_data_dir = Path(raw_data_dir)
        # Log that loader has been initialized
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
        # Try to read the file, catching any errors
        try:
            # Open file in read mode with UTF-8 encoding
            with open(file_path, 'r', encoding='utf-8') as f:
                # Read entire file content into memory
                content = f.read()
            
            # Create metadata dictionary with document information
            metadata = {
                'source': str(file_path),              # Full path to original file
                'filename': file_path.name,             # Just the filename
                'file_type': 'text',                    # Document type
                'file_size_bytes': file_path.stat().st_size,  # File size in bytes
            }
            
            # Log successful file loading
            logger.info(f"Successfully loaded text file: {file_path.name}")
            
            # Return both content and metadata as a tuple
            return content, metadata
            
        except Exception as e:
            # Log any errors that occur during file reading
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
                # Read entire file content
                content = f.read()
            
            # Create metadata dictionary for markdown documents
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
            # Log any errors
            logger.error(f"Error loading markdown file {file_path}: {str(e)}")
            # Return empty values if error occurs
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
                # Parse JSON content into Python dictionary
                json_data = json.load(f)
            
            # Try to extract text content from common field names
            # Check 'text' field first, then 'content', then 'body'
            content = json_data.get('text') or json_data.get('content') or json_data.get('body') or ""
            
            # Create metadata dictionary with JSON metadata
            metadata = {
                'source': str(file_path),              # Full file path
                'filename': file_path.name,             # Filename
                'file_type': 'json',                    # Document type
                'file_size_bytes': file_path.stat().st_size,  # Size in bytes
                # Store any additional metadata from JSON file
                'json_metadata': {k: v for k, v in json_data.items() if k not in ['text', 'content', 'body']},
            }
            
            # Log successful loading
            logger.info(f"Successfully loaded JSON file: {file_path.name}")
            
            # Return content and metadata
            return str(content), metadata
            
        except Exception as e:
            # Log any errors during JSON parsing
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
        # Use provided directory or default to self.raw_data_dir
        directory = Path(directory) if directory else self.raw_data_dir
        
        # Check if directory exists before reading
        if not directory.exists():
            # Log warning if directory doesn't exist
            logger.warning(f"Directory does not exist: {directory}")
            # Return empty list
            return []
        
        # Initialize empty list to store documents
        documents = []
        
        # Iterate through all files in the directory
        for file_path in directory.glob('*'):
            # Skip directories, only process files
            if file_path.is_dir():
                continue
            
            # Determine file type based on extension
            if file_path.suffix.lower() == '.txt':
                # Load as text file
                content, metadata = self.load_text_file(file_path)
            elif file_path.suffix.lower() == '.md':
                # Load as markdown file
                content, metadata = self.load_markdown_file(file_path)
            elif file_path.suffix.lower() == '.json':
                # Load as JSON file
                content, metadata = self.load_json_file(file_path)
            else:
                # Skip unsupported file types
                logger.debug(f"Skipping unsupported file type: {file_path.suffix}")
                continue
            
            # Only add document if content exists
            if content:
                # Append (content, metadata) tuple to documents list
                documents.append((content, metadata))
        
        # Log summary of loaded documents
        logger.info(f"Loaded {len(documents)} documents from {directory}")
        
        # Return list of all loaded documents
        return documents


# ============================================================================
# DOCUMENT CHUNKER CLASS
# ============================================================================
class DocumentChunker:
    """
    Purpose: Split long documents into smaller, overlapping chunks
    
    Why Chunking:
        - Large documents can't fit in embedding models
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
        # Log initialization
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
            # Cap overlap at 80% of max_length to prevent infinite loops
            overlap = int(max_length * 0.8)
            logger.warning(f"Overlap too large, capped at {overlap}")
        
        # Handle empty text case
        if not text or not text.strip():
            # Return empty list if text is empty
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
            
            # Extract chunk from text
            chunk = text[start_idx:end_idx]
            
            # Add chunk to list only if it's not empty
            if chunk.strip():
                chunks.append(chunk)
            
            # If we've reached the end of text, break loop to avoid processing same text
            if end_idx >= len(text):
                break
            
            # Move start position forward for next chunk
            # Move by (max_length - overlap) so next chunk has overlap with current
            # This means: next_start = current_end - overlap
            start_idx = end_idx - overlap
        
        # Log chunking summary
        logger.info(f"Split text into {len(chunks)} chunks (avg length: {len(text)//len(chunks) if chunks else 0})")
        
        # Return list of all chunks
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
        
        # Iterate through each document
        for doc_idx, (content, metadata) in enumerate(documents):
            # Log progress
            logger.info(f"Chunking document {doc_idx + 1}/{len(documents)}: {metadata.get('filename', 'unknown')}")
            
            # Split document content into chunks
            chunks = self.chunk_text(content)
            
            # Process each chunk
            for chunk_idx, chunk_text in enumerate(chunks):
                # Create a dictionary for this chunk containing content and metadata
                chunk_dict = {
                    'chunk_id': f"{metadata.get('filename', 'doc')}_{chunk_idx}",  # Unique ID for chunk
                    'text': chunk_text,                  # The actual chunk text
                    'chunk_index': chunk_idx,            # Position of chunk in document
                    'total_chunks': len(chunks),         # Total chunks from this document
                    'document_metadata': metadata,       # Original document metadata
                    'chunk_length': len(chunk_text),     # Length of this chunk
                }
                
                # Add chunk dictionary to all_chunks list
                all_chunks.append(chunk_dict)
        
        # Log summary of all chunks created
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
    # Log saving operation
    logger.info(f"Saving {len(chunks)} chunks to {output_file}")
    
    try:
        # Open output file in write mode
        with open(output_file, 'w', encoding='utf-8') as f:
            # Iterate through each chunk
            for chunk in chunks:
                # Convert chunk dictionary to JSON string
                json_line = json.dumps(chunk, ensure_ascii=False)
                # Write JSON string to file followed by newline
                f.write(json_line + '\n')
        
        # Log successful save
        logger.info(f"Successfully saved chunks to {output_file}")
        
    except Exception as e:
        # Log any errors during saving
        logger.error(f"Error saving chunks: {str(e)}")
        # Re-raise exception so caller knows about error
        raise
