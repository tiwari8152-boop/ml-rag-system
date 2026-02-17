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
            logger.info(f"Loading model {self.model_name}...")
            self.model = AutoModelForSeq2SeqLM.from_pretrained(
                self.model_name,
                cache_dir=str(MODELS_DIR)
            ).to(self.device)
            logger.info("Generator components loaded successfully.")
            
        except Exception as e:
            logger.error(f"Failed to load generator components: {str(e)}")
            raise

    def generate(self, prompt: str, max_length: int = MAX_GENERATION_LENGTH) -> str:
        """
        Generate a response for a given prompt.
        
        Args:
            prompt (str): Input text prompt
            max_length (int): Maximum length of the generated response
            
        Returns:
            str: Generated text response
        """
        try:
            # Tokenize input
            inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
            
            # Generate output
            outputs = self.model.generate(
                **inputs, 
                max_length=max_length,
                do_sample=True,      # Use sampling for more natural answers
                top_p=0.95,          # Nucleus sampling
                temperature=0.7      # Control randomness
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
