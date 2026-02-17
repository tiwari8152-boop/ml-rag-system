# ============================================================================
# DATA SPLIT MODULE
# ============================================================================
# Purpose: Split the synthetic technical dataset into Training and Validation 
#          sets to ensure we can evaluate the model's performance on unseen data.
# ============================================================================

# Import json for parsing the synthetic dataset
import json
# Import random for shuffling the data to prevent ordering bias
import random
# Import logging for status updates
import logging
# Import Path for robust file handling
from pathlib import Path
# Import typing for clear code structure
from typing import List, Dict, Tuple

# Import configuration for file paths
from src.data_processing.config import DATA_DIR

# Setup logger for the module
logger = logging.getLogger(__name__)

def split_dataset(input_path: Path, train_ratio: float = 0.9) -> Tuple[List[Dict], List[Dict]]:
    """
    Load JSONL data and split into training and evaluation lists.
    
    Args:
        input_path (Path): Path to the synthetic_dataset.jsonl
        train_ratio (float): Percentage of data to use for training (default 90%)
        
    Returns:
        Tuple: (train_list, eval_list)
    """
    # 1. Initialize an empty list to hold all records
    all_data = []
    
    # 2. Open the synthetic dataset file for reading
    with open(input_path, 'r', encoding='utf-8') as f:
        # 3. Read each line, parse as JSON, and add to our list
        for line in f:
            all_data.append(json.loads(line))
            
    # 4. Shuffle the data. This is critical in ML to ensure the 
    #    training and test sets have a similar distribution of topics.
    random.seed(42) # Use a fixed seed for reproducible results
    random.shuffle(all_data)
    
    # 5. Calculate the split point based on the provided ratio
    split_idx = int(len(all_data) * train_ratio)
    
    # 6. Slice the list into two parts
    train_data = all_data[:split_idx]
    eval_data = all_data[split_idx:]
    
    # 7. Provide feedback on the split sizes
    logger.info(f"Split completed: {len(train_data)} training samples, {len(eval_data)} eval samples.")
    
    return train_data, eval_data

def save_splits(train_data: List[Dict], eval_data: List[Dict], output_dir: Path):
    """
    Save the split datasets into separate files for the trainer.
    """
    # 1. Define the output file paths
    train_path = output_dir / "train_dataset.jsonl"
    eval_path = output_dir / "eval_dataset.jsonl"
    
    # 2. Save the Training set
    with open(train_path, 'w', encoding='utf-8') as f:
        for record in train_data:
            f.write(json.dumps(record) + '\n')
            
    # 3. Save the Evaluation set
    with open(eval_path, 'w', encoding='utf-8') as f:
        for record in eval_data:
            f.write(json.dumps(record) + '\n')
            
    logger.info(f"Datasets saved to {output_dir}")

if __name__ == "__main__":
    # Test the split logic
    source = DATA_DIR / "processed" / "synthetic_dataset.jsonl"
    if source.exists():
        t, e = split_dataset(source)
        save_splits(t, e, source.parent)
