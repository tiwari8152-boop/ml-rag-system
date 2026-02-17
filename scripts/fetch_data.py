# ============================================================================
# ArXiv Data Fetching Script
# ============================================================================
# Purpose: Execute the ArXiv data collection process
# This script:
#   1. Cleans existing sample data from raw directory
#   2. Fetches technical abstracts using ArXivFetcher
#   3. Saves them for downstream processing (chunking, indexing)
# ============================================================================

import sys
import logging
from pathlib import Path
import shutil

# Setup paths
current_file = Path(__file__).resolve()
project_root = current_file.parent.parent
sys.path.append(str(project_root))

# Import the fetcher
from src.data_processing.fetcher import ArXivFetcher
from src.data_processing.config import RAW_DATA_DIR

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("fetch_data")

def main():
    """
    Main execution flow for fetching technical data.
    """
    print("\n" + "="*60)
    print("STARTING DOMAIN-SPECIFIC DATA COLLECTION (ArXiv)")
    print("="*60)

    try:
        # Step 1: Clean raw data directory (Remove samples)
        if RAW_DATA_DIR.exists():
            logger.info(f"Cleaning existing data from {RAW_DATA_DIR}...")
            # We only remove .txt files to be safe
            for txt_file in RAW_DATA_DIR.glob("*.txt"):
                txt_file.unlink()
                logger.info(f"Deleted: {txt_file.name}")
        else:
            RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

        # Step 2: Initialize Fetcher
        fetcher = ArXivFetcher(output_dir=RAW_DATA_DIR)

        # Step 3: Fetch and Save
        logger.info("Executing ArXiv fetch...")
        papers = fetcher.fetch_abstracts()
        
        if not papers:
            logger.error("No papers retrieved from ArXiv. Check your connection or query.")
            return

        fetcher.save_papers(papers)
        
        print("\n" + "="*60)
        print(f"SUCCESS: Collected {len(papers)} technical abstracts.")
        print("Ready for pipeline processing and indexing.")
        print("="*60 + "\n")

    except Exception as e:
        logger.error(f"Data collection failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
