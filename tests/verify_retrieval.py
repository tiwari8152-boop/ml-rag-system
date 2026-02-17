# ============================================================================
# Retrieval System Verification Script
# ============================================================================
# Purpose: Verify the end-to-end functionality of the retrieval system
# Steps:
#   1. Run data pipeline to generate chunks
#   2. Index chunks into ChromaDB
#   3. Perform a test search
# ============================================================================

# Import sys to modify python path if needed
import sys
# Import logging to output status messages
import logging
# Import Path for robust file handling
from pathlib import Path

# ============================================================================
# PATH SETUP
# ============================================================================
# Get the absolute path of the current file
current_file = Path(__file__).resolve()
# Get the parent directory (scripts)
scripts_dir = current_file.parent
# Get the project root directory (ml-rag-system)
project_root = scripts_dir.parent

# Add project root to sys.path to ensure we can import 'src' modules
# This allows running the script from anywhere
sys.path.append(str(project_root))

# ============================================================================
# IMPORTS
# ============================================================================
# Import the main data preparation function
from src.data_processing.pipeline import prepare_data
# Import the document indexer class
from src.retrieval.indexer import DocumentIndexer
# Import the vector search engine class
from src.retrieval.search import VectorSearchEngine
# Import the processed data directory constant
from src.data_processing.config import PROCESSED_DATA_DIR

# ============================================================================
# LOGGING SETUP
# ============================================================================
# Configure logging to show info level messages
logging.basicConfig(level=logging.INFO)
# Create a logger specifically for verification
logger = logging.getLogger("verification")

# ============================================================================
# MAIN VERIFICATION FUNCTION
# ============================================================================
def run_verification():
    """
    Main function to run the verification steps.
    """
    # Print a header for the verification process
    print("\n" + "="*60)
    print("STARTING RETRIEVAL SYSTEM VERIFICATION")
    print("="*60)
    
    # ========================================================================
    # STEP 1: DATA PREPARATION
    # ========================================================================
    print("\n[STEP 1] Running Data Pipeline...")
    # Call the prepare_data function from pipeline.py
    # use_sample_data=True ensures we have data to work with
    # This creates samples, loads them, chunks them, and saves to JSONL
    results = prepare_data(use_sample_data=True)
    
    # Check the status of the pipeline execution
    if results.get('status') != 'SUCCESS':
        # Print error message if pipeline failed
        print("❌ Data pipeline failed!")
        # Exit the verification if data is not ready
        return
    
    # Print success message for data pipeline
    print("✅ Data pipeline completed successfully.")
    
    # ========================================================================
    # STEP 2: DOCUMENT INDEXING
    # ========================================================================
    print("\n[STEP 2] Running Document Indexer (ChromaDB)...")
    
    # Get the path to the chunks file from the pipeline results
    # We use the key 'chunks_file' from the results dictionary
    chunks_file_path = Path(results['chunks_file'])
    
    try:
        # Initialize the DocumentIndexer
        # This sets up the ChromaDB client and embedding model
        indexer = DocumentIndexer()
        
        # Index the chunks into ChromaDB
        # pass the path to the chunks file we just created
        indexer.index_documents(chunks_file_path)
        
        # Print success message for indexing
        print("✅ Document indexing completed successfully.")
        
    except Exception as e:
        # Catch and print any errors during indexing
        print(f"❌ Indexing failed: {e}")
        # Exit verification if indexing fails
        return

    # ========================================================================
    # STEP 3: SEARCH VERIFICATION
    # ========================================================================
    print("\n[STEP 3] Running Test Search...")
    
    # Define a test query relevant to the technical data
    query = "What is Algebraic Quantum Intelligence?"
    
    # Print the query we are about to execute
    print(f"Query: '{query}'")
    
    try:
        # Initialize the VectorSearchEngine
        # This sets up the search client and embedding model
        engine = VectorSearchEngine()
        
        # Execute the search
        # limit=3 returns the top 3 most relevant results
        results = engine.search(query, limit=3)
        
        # Check if we got any results back
        if results:
            # Print success message
            print(f"✅ Search successful! Found {len(results)} results.")
            
            # Print details of the top result
            print("\nTop Result:")
            # Get the first result (highest score)
            top_result = results[0]
            
            # Print the similarity score (higher is better)
            print(f"Score: {top_result.score:.4f}")
            
            # Print the source filename from metadata
            print(f"Source: {top_result.metadata.get('filename')}")
            
            # Print the beginning of the text content
            print(f"Text: {top_result.text[:150]}...")
            
        else:
            # Print warning if search worked but found nothing
            print("⚠️ Search completed but returned no results.")
            
    except Exception as e:
        # Catch and print any errors during search
        print(f"❌ Search failed: {e}")
        # Return on error
        return
        
    # ========================================================================
    # COMPLETION
    # ========================================================================
    # Print final completion footer
    print("\n" + "="*60)
    print("VERIFICATION COMPLETE")
    print("="*60)

# ============================================================================
# ENTRY POINT
# ============================================================================
# Check if script is run directly (not imported)
if __name__ == "__main__":
    # Execute the verification function
    run_verification()
