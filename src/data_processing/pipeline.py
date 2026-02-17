# ============================================================================
# Main Data Preparation Pipeline
# ============================================================================
# Purpose: Orchestrate the entire data preparation workflow
# This script:
#   1. Creates sample documents
#   2. Loads documents from raw directory
#   3. Chunks large documents into manageable pieces
#   4. Saves chunks to structured format
#   5. Generates basic statistics and EDA
# ============================================================================

# Import standard library modules
# JSON for handling data serialization
import json
# Logging for tracking application flow
import logging
# Pathlib for robust file path handling
from pathlib import Path
# Typing for better code documentation
from typing import List, Dict

# Import custom modules from data_processing package
# config provides constants and paths
from .config import (
    RAW_DATA_DIR,                # Directory with raw documents
    PROCESSED_DATA_DIR,          # Directory to save processed chunks
    MAX_CHUNK_LENGTH,            # Maximum chunk size
    CHUNK_OVERLAP,               # Overlap between chunks
)
# loader provides document loading classes
from .loader import DocumentLoader, DocumentChunker  # Classes for loading and chunking
# sample_data provides sample generation utility
from .sample_data import create_sample_documents      # Function to create sample data

# ============================================================================
# SETUP LOGGING
# ============================================================================
# Configure logging with timestamp, module name, level, and message
logging.basicConfig(
    level=logging.INFO,  # Log INFO level and above
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'  # Include timestamp
)
logger = logging.getLogger(__name__)  # Get logger for this module


# ============================================================================
# EXPLORATORY DATA ANALYSIS (EDA) FUNCTION
# ============================================================================
def perform_eda(chunks: List[Dict]) -> Dict:
    """
    Perform basic exploratory data analysis on the chunks
    
    Calculates statistics about:
    - Total number of chunks
    - Average chunk length
    - Document distribution
    - Chunk length statistics
    
    Args:
        chunks (List[Dict]): List of chunk dictionaries to analyze
        
    Returns:
        Dict containing EDA statistics
    """
    # Log that EDA analysis is starting
    logger.info("Performing Exploratory Data Analysis (EDA)...")
    
    # Initialize dictionary to store statistics results
    eda_stats = {}
    
    # ========================================================================
    # BASIC STATISTICS
    # ========================================================================
    # Calculate total number of chunks created
    # This gives us an idea of the dataset size
    eda_stats['total_chunks'] = len(chunks)
    
    # Extract all chunk lengths for statistical analysis
    # We iterate through each chunk and get its length property
    chunk_lengths = [chunk['chunk_length'] for chunk in chunks]
    
    # Calculate average length of chunks
    # Avoid division by zero if chunks list is empty
    eda_stats['avg_chunk_length'] = sum(chunk_lengths) / len(chunk_lengths) if chunk_lengths else 0
    
    # Find minimum chunk length in the dataset
    eda_stats['min_chunk_length'] = min(chunk_lengths) if chunk_lengths else 0
    
    # Find maximum chunk length in the dataset
    eda_stats['max_chunk_length'] = max(chunk_lengths) if chunk_lengths else 0
    
    # ========================================================================
    # DOCUMENT STATISTICS
    # ========================================================================
    # Extract unique document sources
    # Use a set to automatically handle uniqueness
    unique_documents = set()
    for chunk in chunks:
        # Get the original document source from metadata
        # Default to 'unknown' if missing
        source = chunk['document_metadata'].get('source', 'unknown')
        # Add to set of unique documents
        unique_documents.add(source)
    
    # Calculate number of unique source documents processed
    eda_stats['unique_documents'] = len(unique_documents)
    
    # Create breakdown of chunks per document
    # This helps identify if any document is disproportionately large
    document_breakdown = {}
    for chunk in chunks:
        # Get document source identifier
        source = chunk['document_metadata'].get('source', 'unknown')
        # Initialize counter if first time seeing this document
        if source not in document_breakdown:
            document_breakdown[source] = 0
        # Increment chunk count for this document
        document_breakdown[source] += 1
    
    # Store the breakdown dictionary in results
    eda_stats['document_breakdown'] = document_breakdown
    
    # ========================================================================
    # CONTENT STATISTICS
    # ========================================================================
    # Calculate total characters across all chunks
    # This represents the total volume of text indexed
    total_chars = sum(chunk_lengths)
    eda_stats['total_characters'] = total_chars
    
    # Calculate approximate number of tokens (rough estimate: 1 token ≈ 4 characters)
    # This is useful for estimating API costs or vector DB requirements
    estimated_tokens = total_chars / 4
    eda_stats['estimated_total_tokens'] = estimated_tokens
    
    # ========================================================================
    # LOGGING OUTPUT
    # ========================================================================
    # Create formatted visual output for user readability
    logger.info("=" * 60)
    logger.info("EXPLORATORY DATA ANALYSIS SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Total Chunks: {eda_stats['total_chunks']}")
    logger.info(f"Unique Documents: {eda_stats['unique_documents']}")
    logger.info(f"Average Chunk Length: {eda_stats['avg_chunk_length']:.0f} characters")
    logger.info(f"Min Chunk Length: {eda_stats['min_chunk_length']} characters")
    logger.info(f"Max Chunk Length: {eda_stats['max_chunk_length']} characters")
    logger.info(f"Total Characters: {eda_stats['total_characters']:,}")
    logger.info(f"Estimated Tokens: {eda_stats['estimated_total_tokens']:,.0f}")
    logger.info("\nChunks by Document:")
    # Print breakdown of chunks per document
    for source, count in document_breakdown.items():
        # Extract just filename from full path for cleaner output
        doc_name = Path(source).name if source != 'unknown' else 'unknown'
        logger.info(f"  - {doc_name}: {count} chunks")
    logger.info("=" * 60)
    
    # Return dictionary with all EDA statistics
    return eda_stats


# ============================================================================
# MAIN DATA PREPARATION FUNCTION
# ============================================================================
def prepare_data(use_sample_data: bool = True, sample_only: bool = False) -> Dict:
    """
    Main function to orchestrate the entire data preparation pipeline
    
    Steps:
    1. Create or use sample documents
    2. Load documents from raw directory
    3. Chunk documents into smaller pieces
    4. Save chunks to processed directory
    5. Perform EDA and generate statistics
    
    Args:
        use_sample_data (bool): Whether to create sample documents if none exist
        sample_only (bool): If True, only use sample data (for testing)
        
    Returns:
        Dictionary containing pipeline results and statistics
    """
    # Log start of data preparation
    logger.info("=" * 60)
    logger.info("STARTING DATA PREPARATION PIPELINE")
    logger.info("=" * 60)
    
    # Initialize result dictionary to return
    result = {}
    
    # ========================================================================
    # STEP 1: CREATE SAMPLE DATA IF NEEDED
    # ========================================================================
    # Check if raw data directory has any files
    # We use glob('*') to check for any existence
    existing_docs = list(RAW_DATA_DIR.glob('*'))
    
    # If no documents exist and use_sample_data is True, create samples
    if not existing_docs and use_sample_data:
        logger.info("No documents found in raw directory.")
        logger.info("Creating sample documents for development...")
        # Create sample document files using helper
        create_sample_documents(RAW_DATA_DIR)
    elif existing_docs:
        # Log how many documents exist
        logger.info(f"Found {len(existing_docs)} existing documents in raw directory")
    
    # ========================================================================
    # STEP 2: LOAD DOCUMENTS
    # ========================================================================
    # Log document loading step
    logger.info("\nStep 1/4: Loading documents from raw directory...")
    
    # Create instance of DocumentLoader initialized with raw data dir
    loader = DocumentLoader(RAW_DATA_DIR)
    
    # Load all documents from the raw data directory
    # Returns a list of (content, metadata) tuples
    documents = loader.load_directory(RAW_DATA_DIR)
    
    # Check if any documents were loaded
    if not documents:
        # Log error if no documents found
        logger.error("No documents were loaded. Pipeline cannot continue.")
        result['status'] = 'FAILED'
        result['error'] = 'No documents found'
        return result
    
    # Store number of loaded documents in results
    result['documents_loaded'] = len(documents)
    # Log successful loading
    logger.info(f"Successfully loaded {len(documents)} documents")
    
    # ========================================================================
    # STEP 3: CHUNK DOCUMENTS
    # ========================================================================
    # Log chunking step
    logger.info(f"\nStep 2/4: Chunking documents (chunk_size={MAX_CHUNK_LENGTH}, overlap={CHUNK_OVERLAP})...")
    
    # Create instance of DocumentChunker with configured parameters
    chunker = DocumentChunker(chunk_length=MAX_CHUNK_LENGTH, overlap=CHUNK_OVERLAP)
    
    # Chunk all documents into smaller pieces
    chunks = chunker.chunk_documents(documents)
    
    # Store number of chunks created
    result['chunks_created'] = len(chunks)
    # Log successful chunking
    logger.info(f"Successfully created {len(chunks)} chunks")
    
    # ========================================================================
    # STEP 4: SAVE CHUNKS
    # ========================================================================
    # Log saving step
    logger.info("\nStep 3/4: Saving chunks to processed directory...")
    
    # Create output filename with timestamp (or static name for now)
    output_file = PROCESSED_DATA_DIR / 'all_documents_chunks.jsonl'
    
    try:
        # Open file in write mode for saving JSON Lines format
        with open(output_file, 'w', encoding='utf-8') as f:
            # Iterate through each chunk
            for chunk in chunks:
                # Convert chunk to JSON string (ensure_ascii=False for unicode support)
                json_line = json.dumps(chunk, ensure_ascii=False)
                # Write JSON line followed by newline character
                f.write(json_line + '\n')
        
        # Log successful save
        logger.info(f"Successfully saved all chunks to {output_file}")
        # Store output path in results
        result['chunks_file'] = str(output_file)
        
    except Exception as e:
        # Log error if saving fails
        logger.error(f"Error saving chunks: {str(e)}")
        result['status'] = 'FAILED'
        result['error'] = f'Error saving chunks: {str(e)}'
        return result
    
    # ========================================================================
    # STEP 5: PERFORM EDA
    # ========================================================================
    # Log EDA step
    logger.info("\nStep 4/4: Performing Exploratory Data Analysis...")
    
    # Call EDA function to analyze chunks
    eda_stats = perform_eda(chunks)
    
    # Store EDA statistics in results
    result['eda_stats'] = eda_stats
    
    # ========================================================================
    # SAVE METADATA
    # ========================================================================
    # Log saving metadata
    logger.info("\nSaving pipeline metadata...")
    
    # Create metadata file to document this preparation run
    metadata_file = PROCESSED_DATA_DIR / 'preparation_metadata.json'
    
    try:
        # Create metadata dictionary with complete run information
        metadata = {
            'pipeline_status': 'SUCCESS',               # Status of pipeline
            'documents_processed': len(documents),      # Number of documents loaded
            'total_chunks': len(chunks),                # Total chunks created
            'chunk_config': {
                'chunk_length': MAX_CHUNK_LENGTH,      # Configured chunk size
                'overlap': CHUNK_OVERLAP,              # Configured overlap
            },
            'eda_summary': eda_stats,                  # EDA statistics
            'output_file': str(output_file),           # Where chunks are saved
        }
        
        # Write metadata to JSON file
        with open(metadata_file, 'w', encoding='utf-8') as f:
            # Dump metadata with nice formatting (4-space indentation)
            json.dump(metadata, f, indent=4, ensure_ascii=False)
        
        # Log successfully created metadata file
        logger.info(f"Saved metadata to {metadata_file}")
        
    except Exception as e:
        # Log error if metadata save fails (not fatal, so we just warn)
        logger.warning(f"Could not save metadata: {str(e)}")
    
    # ========================================================================
    # FINAL SUMMARY
    # ========================================================================
    # Set status to success
    result['status'] = 'SUCCESS'
    
    # Log final summary
    logger.info("\n" + "=" * 60)
    logger.info("DATA PREPARATION PIPELINE COMPLETED SUCCESSFULLY!")
    logger.info("=" * 60)
    logger.info(f"✓ Documents loaded: {result['documents_loaded']}")
    logger.info(f"✓ Chunks created: {result['chunks_created']}")
    logger.info(f"✓ Output saved to: {output_file}")
    logger.info(f"✓ Metadata saved to: {metadata_file}")
    logger.info("=" * 60)
    
    # Return complete results dictionary
    return result


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================
if __name__ == "__main__":
    """
    Entry point when script is run directly
    Executes the complete data preparation pipeline
    """
    # Call main preparation function with sample data enabled
    results = prepare_data(use_sample_data=True)
    
    # Print results for user verification in console
    print("\n" + "=" * 60)
    print("PIPELINE RESULTS")
    print("=" * 60)
    # Print each key-value pair from results
    for key, value in results.items():
        if key != 'eda_stats':  # Skip large EDA stats for cleaner output
            print(f"{key}: {value}")
    print("=" * 60)
