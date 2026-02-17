# ============================================================================
# LLM Generation Module
# ============================================================================
# Purpose: Handle text generation using a local free LLM (Flan-T5)
# This module:
#   1. Loads the tokenizer and model (google/flan-t5-base)
#   2. Handles prompt encoding and generation
#   3. Works on CPU for compatibility
# ============================================================================

# Import typing for type hinting
from typing import Optional
# Import logging for tracking operations
import logging
# Import PyTorch for deep learning operations
import torch
# Import Transformers for easy model loading and generation
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
try:
    from peft import PeftModel
except ImportError:
    PeftModel = None

# Import configuration constants
from src.data_processing.config import LLM_MODEL_NAME, MAX_GENERATION_LENGTH, MODELS_DIR

# ============================================================================
# SETUP LOGGING
# ============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# GENERATOR CLASS
# ============================================================================
class Generator:
    """
    Wrapper class for HuggingFace Transformers to handle local text generation.
    """
    
    def __init__(self, model_name: str = LLM_MODEL_NAME):
        """
        Initialize the Generator by loading the model and tokenizer.
        """
        self.model_name = model_name
        
        # Determine device (MPS for Mac, CUDA for Nvidia, CPU otherwise)
        if torch.cuda.is_available():
            self.device = "cuda"
        elif hasattr(torch.backends, 'mps') and torch.backends.mps.is_available():
            self.device = "mps"
        else:
            self.device = "cpu"
            
        logger.info(f"Initializing generator on device: {self.device}")
        
        try:
            # Load the tokenizer
            logger.info(f"Loading tokenizer for {self.model_name} from {MODELS_DIR}...")
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                cache_dir=str(MODELS_DIR)
            )
            
            # Load the model
            logger.info(f"Loading base model {self.model_name}...")
            self.base_model = AutoModelForSeq2SeqLM.from_pretrained(
                self.model_name,
                cache_dir=str(MODELS_DIR)
            ).to(self.device)
            
            self.ft_model = None
            self.current_mode = "base"
            
            # Pre-load LoRA if it exists
            self.lora_base_path = MODELS_DIR / "technical-flan-t5-lora"
            self.lora_path = None
            
            # Check for checkpoints inside the lora folder
            if self.lora_base_path.exists():
                checkpoints = list(self.lora_base_path.glob("checkpoint-*"))
                if checkpoints:
                    # Use the latest checkpoint
                    self.lora_path = sorted(checkpoints, key=lambda x: int(x.name.split('-')[-1]))[-1]
                else:
                    self.lora_path = self.lora_base_path
            
            if PeftModel and self.lora_path and (self.lora_path / "adapter_config.json").exists():
                try:
                    logger.info(f"Loading LoRA adapters from {self.lora_path}...")
                    self.ft_model = PeftModel.from_pretrained(self.base_model, str(self.lora_path))
                    logger.info("LoRA adapters loaded successfully.")
                except Exception as e:
                    logger.warning(f"Could not load LoRA adapters: {e}")
            else:
                logger.warning(f"LoRA adapters not found at {self.lora_path or self.lora_base_path}")
            
            logger.info("Generator components loaded successfully.")
            
        except Exception as e:
            logger.error(f"Failed to load generator components: {str(e)}")
            raise

    def generate(self, prompt: str, max_length: int = MAX_GENERATION_LENGTH, model_type: str = "lora") -> str:
        """
        Generate a response for a given prompt using specified model type.
        
        Args:
            prompt (str): Input text prompt
            max_length (int): Maximum length of the generated response
            model_type (str): "base" or "lora"
            
        Returns:
            str: Generated text response
        """
        try:
            # Use the requested model
            model = self.base_model
            if model_type == "lora" and self.ft_model:
                model = self.ft_model
                logger.info("Using Fine-Tuned (LoRA) model for generation.")
            else:
                logger.info("Using Base model for generation.")

            # Tokenize input
            inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
            
            # Generate output
            outputs = model.generate(
                **inputs, 
                max_length=max_length,
                do_sample=True,
                top_p=0.92,          # Slightly tighter nucleus sampling
                temperature=0.6,     # Reduced randomness for more focused answers
                repetition_penalty=1.2 # Prevent repetition
            )
            
            # Decode output
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            return response.strip()
            
        except Exception as e:
            logger.error(f"Error during generation: {str(e)}")
            return "Error: Unable to generate a response."

# ============================================================================
# MAIN EXECUTION (TESTING)
# ============================================================================
if __name__ == "__main__":
    """
    Test the Generator directly
    """
    gen = Generator()
    test_prompt = "Explain RAG in one sentence."
    print(f"\nPrompt: {test_prompt}")
    answer = gen.generate(test_prompt)
    print(f"Answer: {answer}")
