import sys
from pathlib import Path

# Setup paths
sys.path.append('.')
from src.generation.generator import Generator

def compare_models():
    print("Loading models (this may take a moment)...")
    gen = Generator()
    
    prompts = [
        "What is the future of machine learning in one sentence?",
        "Explain quantum computing to a researcher.",
        "How do we evaluate RAG systems?"
    ]
    
    print("\n" + "="*80)
    print("RAW MODEL COMPARISON (NO RAG)")
    print("="*80)
    
    for prompt in prompts:
        print(f"\nPROMPT: {prompt}")
        
        # Base
        base_ans = gen.generate(prompt, model_type="base")
        print(f"[BASE MODEL]: {base_ans}")
        
        # LoRA
        lora_ans = gen.generate(prompt, model_type="lora")
        print(f"[LoRA MODEL]: {lora_ans}")
        print("-" * 40)

if __name__ == "__main__":
    compare_models()
