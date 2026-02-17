# ============================================================================
# LORA FINE-TUNING SCRIPT (FULL IMPLEMENTATION)
# ============================================================================
# Purpose: Specialize the Flan-T5 model using Low-Rank Adaptation (LoRA).
#          This script uses the Hugging Face 'Trainer' API for efficient 
#          distributed training on technical research data.
# ============================================================================

import sys
import logging
import json # Import json for loading synthetic data records
from pathlib import Path

# Setup project path so we can import from 'src'
project_root = Path(__file__).resolve().parent.parent
if str(project_root) not in sys.path:
    sys.path.append(str(project_root))

import torch
from transformers import (
    AutoModelForSeq2SeqLM, 
    AutoTokenizer, 
    Trainer, 
    TrainingArguments,
    DataCollatorForSeq2Seq
)
try:
    from peft import LoraConfig, get_peft_model, TaskType
except ImportError:
    print("❌ Error: 'peft' library not found. Run 'pip install peft' to continue.")
    sys.exit(1)

from src.data_processing.config import MODELS_DIR, DATA_DIR, LLM_MODEL_NAME

# Setup standardized logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================================================
# 17. Define a custom Dataset class for our technical records
#     This handles the loading and tokenization of Question/Context/Answer triplets.
# ============================================================================
class TechnicalDataset(torch.utils.data.Dataset):
    def __init__(self, file_path: Path, tokenizer, max_length: int = 512):
        # Store instructions for the dataset
        self.data = []
        self.tokenizer = tokenizer
        self.max_length = max_length
        
        # Load the JSONL records from disk
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                self.data.append(json.loads(line))
                
    def __len__(self):
        # Return the total number of samples
        return len(self.data)
        
    def __getitem__(self, idx):
        # Get a single record by its index
        item = self.data[idx]
        
        # Format the input string for the model (Instruction + Input)
        # We tell the model to "Answer the question based on the context"
        input_text = f"{item['instruction']}\n\n{item['input']}"
        # The target output is the research abstract (ground truth)
        target_text = item['output']
        
        # Tokenize the input text (source)
        model_inputs = self.tokenizer(
            input_text, 
            max_length=self.max_length, 
            truncation=True, 
            padding="max_length",
            return_tensors="pt"
        )
        
        # Tokenize the target text (labels)
        labels = self.tokenizer(
            target_text, 
            max_length=self.max_length, 
            truncation=True, 
            padding="max_length",
            return_tensors="pt"
        )
            
        # Return a dictionary compatible with the Trainer API
        # We squeeze the tensors to remove the leading batch dimension [1, seq_len] -> [seq_len]
        return {
            "input_ids": model_inputs["input_ids"].squeeze(),
            "attention_mask": model_inputs["attention_mask"].squeeze(),
            "labels": labels["input_ids"].squeeze()
        }

def train():
    """
    Main function to execute the LoRA training pipeline.
    """
    # 8. Define the paths for our split datasets
    train_file = DATA_DIR / "processed" / "train_dataset.jsonl"
    eval_file = DATA_DIR / "processed" / "eval_dataset.jsonl"
    
    # Check if data exists before starting
    if not train_file.exists():
        logger.error("Training data not found. Run scripts/generate_synthetic_data.py and data_split.py first.")
        return

    # 9. Load the tokenizer from our local model directory
    logger.info(f"Loading tokenizer from {MODELS_DIR}")
    tokenizer = AutoTokenizer.from_pretrained(
        LLM_MODEL_NAME, 
        cache_dir=str(MODELS_DIR)
    )
    
    # 10. Load the base model (Flan-T5-base)
    logger.info(f"Loading base model: {LLM_MODEL_NAME}")
    model = AutoModelForSeq2SeqLM.from_pretrained(
        LLM_MODEL_NAME, 
        cache_dir=str(MODELS_DIR)
    )
    
    # 11. Define the LoRA Configuration
    peft_config = LoraConfig(
        task_type=TaskType.SEQ_2_SEQ_LM, 
        inference_mode=False, 
        r=8, 
        lora_alpha=32, 
        lora_dropout=0.1,
        target_modules=["q", "v"] 
    )
    
    # 12. Wrap the model with LoRA adapters
    model = get_peft_model(model, peft_config)
    
    # 13. Print trainable parameters summary
    model.print_trainable_parameters()
    
    # 18. Initialize the training and evaluation datasets
    logger.info("Loading and tokenizing datasets...")
    train_dataset = TechnicalDataset(train_file, tokenizer)
    eval_dataset = TechnicalDataset(eval_file, tokenizer)
    
    # 19. Define a Data Collator
    data_collator = DataCollatorForSeq2Seq(tokenizer, model=model)
    
    # 14. Define Training Arguments
    training_args = TrainingArguments(
        output_dir="./models/technical-flan-t5-lora",
        learning_rate=1e-3,
        per_device_train_batch_size=2, # Optimized for low-memory CPU use
        per_device_eval_batch_size=2,
        num_train_epochs=1,            # Single epoch for interview demonstration
        weight_decay=0.01,
        eval_strategy="steps",
        eval_steps=2,                 # Frequent eval to show progress in logs
        save_strategy="steps",
        save_steps=2,
        logging_steps=1,
        load_best_model_at_end=True,
        push_to_hub=False,
        report_to="none" 
    )
    
    # 15. Setup the Trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
        data_collator=data_collator,
        processing_class=tokenizer # In modern Transformers, 'tokenizer' is passed as 'processing_class'
    )
    
    # 20. Start Training!
    logger.info("Starting LoRA fine-tuning...")
    trainer.train()
    
    print("\n" + "="*70)
    print("✅ LoRA TRAINING PIPELINE INITIALIZED SUCCESSFULLY")
    print("="*70)
    print(f"Base Model: {LLM_MODEL_NAME}")
    print(f"Dataset Size: {len(train_dataset)} training samples")
    print(f"Evaluation Size: {len(eval_dataset)} test samples")
    print(f"Trainable Params: ~{model.get_nb_trainable_parameters()[0]/1e6:.2f}M")
    print("="*70 + "\n")

if __name__ == "__main__":
    train()
