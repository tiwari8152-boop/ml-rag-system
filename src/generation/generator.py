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

# Import llama-cpp-python for GGUF models (Phi-3)
try:
    from llama_cpp import Llama
except ImportError:
    Llama = None

# Import configuration constants
from src.data_processing.config import (
    LLM_MODEL_NAME, 
    MAX_GENERATION_LENGTH, 
    MODELS_DIR,
    PHI3_MODEL_PATH
)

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
    Wrapper class for LLM backends (Transformers & Llama-cpp) to handle local generation.
    """
    
    def __init__(self, model_name: str = LLM_MODEL_NAME):
        """
        Initialize the Generator by loading models.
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
            # 1. Load the Transformers (Flan-T5) components
            logger.info(f"Loading tokenizer for {self.model_name} from {MODELS_DIR}...")
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                cache_dir=str(MODELS_DIR)
            )
            
            logger.info(f"Loading base model {self.model_name}...")
            self.base_model = AutoModelForSeq2SeqLM.from_pretrained(
                self.model_name,
                cache_dir=str(MODELS_DIR)
            ).to(self.device)
            
            self.ft_model = None
            
            # Pre-load LoRA if it exists
            self.lora_base_path = MODELS_DIR / "technical-flan-t5-lora"
            self.lora_path = None
            
            if self.lora_base_path.exists():
                checkpoints = list(self.lora_base_path.glob("checkpoint-*"))
                if checkpoints:
                    self.lora_path = sorted(checkpoints, key=lambda x: int(x.name.split('-')[-1]))[-1]
                else:
                    self.lora_path = self.lora_base_path
            
            if PeftModel and self.lora_path and (self.lora_path / "adapter_config.json").exists():
                try:
                    logger.info(f"Loading LoRA adapters from {self.lora_path}...")
                    self.ft_model = PeftModel.from_pretrained(self.base_model, str(self.lora_path))
                except Exception as e:
                    logger.warning(f"Could not load LoRA adapters: {e}")
            
            # 2. Load Phi-3 GGUF if available
            self.phi3_model = None
            if Llama and PHI3_MODEL_PATH.exists():
                try:
                    logger.info(f"Loading Phi-3 GGUF model from {PHI3_MODEL_PATH}...")
                    # We use n_ctx=2048 to save memory but still provide good context
                    self.phi3_model = Llama(
                        model_path=str(PHI3_MODEL_PATH),
                        n_ctx=2048,
                        n_threads=4,  # Adjust based on CPU cores
                        verbose=False
                    )
                    logger.info("Phi-3 GGUF model loaded successfully.")
                except Exception as e:
                    logger.warning(f"Could not load Phi-3 GGUF: {e}")
            else:
                logger.info("Phi-3 GGUF model not found or llama-cpp-python not installed.")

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
            model_type (str): "base", "lora", or "phi3"
            
        Returns:
            str: Generated text response
        """
        try:
            # Case 1: Phi-3 (Native Llama-cpp)
            if (model_type == "phi3" or model_type == "lora_rag") and self.phi3_model:
                logger.info("Using Phi-3 (GGUF) model for generation.")
                output = self.phi3_model(
                    prompt,
                    max_tokens=max_length,
                    stop=["<|end|>", "<|user|>", "<|system|>"],
                    echo=False,
                    temperature=0.7
                )
                return output['choices'][0]['text'].strip()

            # Case 2: Transformers (T5)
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
                top_p=0.92,
                temperature=0.6,
                repetition_penalty=1.2
            )
            
            # Decode output
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            return response.strip()
            
        except Exception as e:
            logger.error(f"Error during generation: {str(e)}")
            return f"Error: Unable to generate a response ({str(e)})."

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
