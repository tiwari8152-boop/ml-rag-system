# ============================================================================
# Synthetic Dataset Generator Module
# ============================================================================
# Purpose: Generate Question/Answer pairs from technical documents to create
#          a specialized training dataset for fine-tuning.
# This module:
#   1. Loads processed text chunks
#   2. Uses the local LLM to generate scientific questions
#   3. Formats results for fine-tuning (LoRA)
# ============================================================================

# Import json for handling data records
import json
# Import logging for status updates
import logging
# Import Path for file operations
from pathlib import Path
# Import Typing for robust code hinting
from typing import List, Dict, Optional

# Import the Generator class (our LLM wrapper)
from src.generation.generator import Generator
# Import configuration constants
from src.data_processing.config import (
    QUESTION_GEN_PROMPT, 
    SYNTHETIC_DATA_PATH,
    PROCESSED_DATA_DIR
)

# Setup logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SyntheticDatasetGenerator:
    """
    Class responsible for creating synthetic training data using a local LLM.
    """
    
    def __init__(self):
        """
        Initialize the generator by loading the local LLM.
        """
        # Load our local FLAN-T5 model
        self.generator = Generator()
        logger.info("Synthetic Dataset Generator initialized with local LLM.")

    def generate_pair(self, context: str) -> Optional[Dict]:
        """
        Generate a single Question-Answer pair from a context chunk.
        
        Args:
            context (str): The technical abstract or text chunk
            
        Returns:
            Dict: A dictionary containing 'instruction', 'input', and 'output'
        """
        # 1. Construct the prompt for question generation
        # We inject the context into our pre-defined template
        prompt = QUESTION_GEN_PROMPT.format(context=context)
        
        # 2. Get the LLM to generate a question
        # We use a lower max_length as questions are usually short
        question = self.generator.generate(prompt, max_length=100)
        
        # 3. Basic cleanup
        # If the model failed or returned a generic error, we skip this record
        if not question or "Error:" in question:
            return None
            
        # 4. Format for instruction fine-tuning
        # This structure is standard for many training frameworks
        return {
            "instruction": "Answer the following technical question based on the provided research context.",
            "input": f"Context: {context}\n\nQuestion: {question}",
            "output": context # In our case, the 'answer' is contained in the context
        }

    def process_chunks(self, chunks_path: Path, limit: Optional[int] = None) -> List[Dict]:
        """
        Load chunks from a JSONL file and generate a synthetic dataset.
        
        Args:
            chunks_path (Path): Path to the processed chunks JSONL
            limit (int): Optional limit to number of records processed
            
        Returns:
            List[Dict]: The generated dataset
        """
        dataset = []
        # Check if the input file actually exists
        if not chunks_path.exists():
            logger.error(f"Chunks file not found: {chunks_path}")
            return []

        # Open the JSONL file for reading
        with open(chunks_path, 'r', encoding='utf-8') as f:
            # Read each line as a JSON object
            for i, line in enumerate(f):
                # Apply limit if specified
                if limit and i >= limit:
                    break
                    
                # Parse the chunk record
                record = json.loads(line)
                # Extract the text content
                text = record.get('text', '')
                
                # Generate a Q/A pair for this text
                logger.info(f"Generating synthetic record {i+1}...")
                pair = self.generate_pair(text)
                
                # Add to dataset if generation was successful
                if pair:
                    dataset.append(pair)
                    
        return dataset

    def save_dataset(self, dataset: List[Dict], output_path: Path = SYNTHETIC_DATA_PATH):
        """
        Save the generated dataset to a JSONL file.
        """
        # Ensure parent directory exists
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write records one by one to a JSONL file
        with open(output_path, 'w', encoding='utf-8') as f:
            for record in dataset:
                f.write(json.dumps(record) + '\n')
                
        logger.info(f"Successfully saved {len(dataset)} records to {output_path}")

# ============================================================================
# MAIN EXECUTION (FOR TESTING)
# ============================================================================
if __name__ == "__main__":
    # Initialize the generator
    gen = SyntheticDatasetGenerator()
    
    # Path to our technical chunks
    # Note: Using the standard output of the pipeline
    chunks_file = PROCESSED_DATA_DIR / "all_documents_chunks.jsonl"
    
    # Run a small test batch (e.g., 2 records)
    test_data = gen.process_chunks(chunks_file, limit=2)
    
    # Save the test output
    gen.save_dataset(test_data)
