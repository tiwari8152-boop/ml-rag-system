#!/usr/bin/env python
# ============================================================================
# Data Preparation Script - Main Entry Point
# ============================================================================
# Purpose: Run the complete data preparation pipeline from command line
# Usage: python data_prepare.py
# 
# What this script does:
#   1. Loads raw documents
#   2. Chunks documents into semantic pieces
#   3. Generates basic statistics
#   4. Saves processed data in structured format
# ============================================================================

# Import system libraries
import sys
# Import Path for cross-platform file operations
from pathlib import Path

# Add project root to Python path so imports work correctly
# This allows importing from src module
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import the main data preparation function from our pipeline module
from src.data_processing import prepare_data

# Import logging for console output
import logging

# ============================================================================
# SETUP LOGGING FOR CONSOLE OUTPUT
# ============================================================================
# Configure logging to show detailed information during execution
logging.basicConfig(
    level=logging.INFO,  # Show INFO level messages and above
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'  # Include timestamp
)
# Get logger for this script
logger = logging.getLogger(__name__)


# ============================================================================
# MAIN FUNCTION
# ============================================================================
def main():
    """
    Main entry point for data preparation script
    Executes the complete pipeline and displays results
    """
    # Print banner for visual clarity
    print("\n" + "="*70)
    print("🚀 DATA PREPARATION PIPELINE - WEEK 2")
    print("="*70)
    print("This script will:")
    print("  1. Create sample documents (if needed)")
    print("  2. Load all documents from raw directory")
    print("  3. Chunk documents into semantic pieces")
    print("  4. Save processed data in JSONL format")
    print("  5. Perform exploratory data analysis")
    print("="*70 + "\n")
    
    try:
        # Execute the main data preparation pipeline
        # This returns a dictionary with results and statistics
        results = prepare_data(use_sample_data=True)
        
        # Check if pipeline was successful
        if results.get('status') == 'SUCCESS':
            # Print success message with key metrics
            print("\n" + "="*70)
            print("✅ DATA PREPARATION COMPLETED SUCCESSFULLY!")
            print("="*70)
            print(f"📊 Documents Processed: {results.get('documents_loaded', 0)}")
            print(f"🔀 Chunks Created: {results.get('chunks_created', 0)}")
            print(f"📁 Output File: {results.get('chunks_file', 'N/A')}")
            
            # Extract EDA statistics for display
            eda = results.get('eda_stats', {})
            if eda:
                print("\n📈 DATA STATISTICS:")
                print(f"   - Total Characters: {eda.get('total_characters', 0):,}")
                print(f"   - Avg Chunk Length: {eda.get('avg_chunk_length', 0):.0f} chars")
                print(f"   - Estimated Tokens: {eda.get('estimated_total_tokens', 0):,.0f}")
        else:
            # Print error message if pipeline failed
            print("\n" + "="*70)
            print("❌ DATA PREPARATION FAILED!")
            print("="*70)
            print(f"Error: {results.get('error', 'Unknown error')}")
            # Return error exit code
            return 1
        
        # Print completion message
        print("\n✨ Next Steps:")
        print("   1. Review generated chunks in data/processed/")
        print("   2. Start working on embedding generation (Week 3)")
        print("   3. Set up vector database (Weaviate)")
        print("="*70 + "\n")
        
        # Return success exit code (0 means success)
        return 0
        
    except Exception as e:
        # Handle any unexpected errors
        logger.error(f"Fatal error in data preparation: {str(e)}", exc_info=True)
        print(f"\n❌ FATAL ERROR: {str(e)}")
        # Return error exit code
        return 1


# ============================================================================
# SCRIPT ENTRY POINT
# ============================================================================
if __name__ == "__main__":
    """
    This block runs when script is executed directly
    It calls the main function and exits with appropriate code
    """
    # Call main function and get exit code
    exit_code = main()
    
    # Exit with the appropriate code
    sys.exit(exit_code)
