# ============================================================================
# Sample Data Generator - Create sample documents for development
# ============================================================================
# Purpose: Generate sample documents for testing the data pipeline
#          without needing to download large external datasets
# This is useful for:
#   - Development and testing the pipeline
#   - Validating chunking and processing logic
#   - Quick prototyping without external dependencies
# ============================================================================

# Import JSON for structured data handling
import json
# Import logging for tracking operations
import logging
# Import pathlib for cross-platform file paths
from pathlib import Path

# Import configuration from config module
from .config import RAW_DATA_DIR

# ============================================================================
# SETUP LOGGING
# ============================================================================
# Configure logging to track what's happening during data creation
logging.basicConfig(
    level=logging.INFO,  # Show INFO level and above
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'  # Format for log messages
)
logger = logging.getLogger(__name__)  # Get logger for this module


# ============================================================================
# SAMPLE DOCUMENTS
# ============================================================================
# Collection of sample documents to use for development and testing
# These cover various topics relevant to a knowledge assistant
# Each dictionary represents one document with filename and content

SAMPLE_DOCUMENTS = [
    {
        'filename': 'transformer_architecture.txt',
        'content': """
TRANSFORMER ARCHITECTURES IN DEEP LEARNING

1. INTRODUCTION
The Transformer architecture, introduced in "Attention is All You Need" (2017), has become the standard for natural language processing. It relies solely on attention mechanisms, dispensing with recurrence and convolutions.

2. MULTI-HEAD ATTENTION
The core component of the Transformer is the Multi-Head Attention mechanism. It allows the model to jointly attend to information from different representation subspaces at different positions.

3. POSITIONAL ENCODING
Since the model contains no recurrence or convolution, positional encodings are added to the input embeddings at the bottoms of the encoder and decoder stacks to provide information about the relative or absolute position of the tokens.

4. SCALING LAWS
Recent research shows that Transformer performance scales predictably with dataset size, model parameters, and compute budget, leading to the development of Large Language Models (LLMs).
        """
    },
    {
        'filename': 'reinforcement_learning_overview.txt',
        'content': """
REINFORCEMENT LEARNING: POLICY GRADIENTS AND PPO

1. MDP FRAMEWORK
Reinforcement Learning (RL) is typically modeled as a Markov Decision Process (MDP), where an agent interacts with an environment to maximize cumulative reward.

2. POLICY GRADIENT METHODS
Policy gradient methods directly optimize the policy function by computing the gradient of the expected reward with respect to the policy parameters.

3. PROXIMAL POLICY OPTIMIZATION (PPO)
PPO is a popular RL algorithm that improves training stability by constraining the policy update. It uses a "clipped" objective function to prevent the new policy from moving too far from the old policy.

4. REWARD SHAPING
Designing reward functions is a critical challenge in RL. Reward shaping involves providing intermediate rewards to guide the agent toward the final goal in environments with sparse rewards.
        """
    },
    {
        'filename': 'diffusion_models_generative_ai.txt',
        'content': """
Denoising Diffusion Probabilistic Models (DDPM)

1. FORWARD PROCESS
The forward process involves adding Gaussian noise to an image over several steps until it becomes pure white noise.

2. REVERSE PROCESS
The model learns to reverse this process by predicting and removing the noise added at each step. This allows the generation of high-quality images from random noise.

3. APPLICATIONS
Diffusion models have surpassed GANs in image quality and variety. They power major generative AI systems like DALL-E and Stable Diffusion.

4. LATENT DIFFUSION
Computing diffusion in high-dimensional pixel space is expensive. Latent Diffusion Models (LDM) perform the process in a compressed latent space, significantly reducing compute requirements.
        """
    },
    {
        'filename': 'rag_systems_explained.txt',
        'content': """
RETRIEVAL-AUGMENTED GENERATION (RAG) FOR FAITHFUL AI

1. PROBLEM: HALLUCINATIONS
Large Language Models often generate confident but factually incorrect information (hallucinations) because they rely solely on internal probabilistic weights.

2. SOLUTION: EXTERNAL KNOWLEDGE
RAG systems augment the LLM by retrieving relevant document chunks from an external database (like ChromaDB or Weaviate) and providing them as context to the generator.

3. COMPONENT FLOW
- Query Embedding: The user's question is converted into a vector.
- Vector Search: The system finds the most similar vectors in the database.
- Contextual Generation: The LLM generates an answer based strictly on the retrieved context.

4. KEY BENEFITS
RAG provides source attribution, enables the use of private or real-time data, and reduces the need for expensive model fine-tuning.
        """
    },
    {
        'filename': 'computer_vision_vit.txt',
        'content': """
VISION TRANSFORMERS (ViT) VS CNNs

1. CONVOLUTIONAL NEURAL NETWORKS (CNN)
CNNs have traditionally dominated computer vision using local receptive fields and weight sharing to achieve translation invariance.

2. TRANSFORMERS FOR VISION
The Vision Transformer (ViT) applies the standard Transformer architecture directly to sequences of image patches. Each image is split into fixed-size patches, linearly embedded, and processed as tokens.

3. GLOBAL VS LOCAL
Unlike CNNs which focus on local features, ViT's self-attention allows for global dependency modeling from the very first layer.

4. LARGE-SCALE PRE-TRAINING
ViT typically requires significantly more data than CNNs to achieve competitive performance. However, when pre-trained on massive datasets (like JFT-300M), they can outperform state-of-the-art CNNs.
        """
    }
]


# ============================================================================
# UTILITY FUNCTION TO CREATE SAMPLE DATA
# ============================================================================
def create_sample_documents(output_dir: Path = RAW_DATA_DIR) -> None:
    """
    Create sample documents in the raw data directory
    
    Args:
        output_dir (Path): Directory where documents will be saved
    """
    # Convert to Path object if string is passed for safety
    output_dir = Path(output_dir)
    
    # Create directory if it doesn't exist
    # parents=True allows creating nested directories
    # exist_ok=True prevents error if directory already exists
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Log that we're creating sample documents
    logger.info(f"Creating {len(SAMPLE_DOCUMENTS)} sample documents in {output_dir}")
    
    # Iterate through each sample document from the global list
    for doc in SAMPLE_DOCUMENTS:
        # Get the filename from document metadata
        filename = doc['filename']
        # Get the content from document metadata
        content = doc['content']
        
        # Create full path for output file
        file_path = output_dir / filename
        
        try:
            # Open file in write mode with UTF-8 encoding
            with open(file_path, 'w', encoding='utf-8') as f:
                # Write document content to file
                f.write(content)
            
            # Log successful creation
            logger.info(f"Created sample document: {filename}")
            
        except Exception as e:
            # Log any errors that occur (e.g. permission issues)
            logger.error(f"Error creating sample document {filename}: {str(e)}")
    
    # Log summary of all created documents
    logger.info(f"Successfully created all {len(SAMPLE_DOCUMENTS)} sample documents")


# ============================================================================
# MAIN FUNCTION
# ============================================================================
if __name__ == "__main__":
    """
    Entry point for this module
    Creates sample documents when run directly
    """
    # Call function to create sample documents
    create_sample_documents()
