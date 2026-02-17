# Setup Guide - Technical RAG System

This guide will walk you through setting up the local RAG system on your machine.

## Prerequisites

- **Python**: 3.10 or higher
- **RAM**: 4GB minimum (8GB+ recommended for better performance)
- **Disk Space**: ~2GB (mostly for model weights)
- **OS**: Windows (optimized for PowerShell)

## Installation Steps

### 1. Clone & Initialize

```powershell
# Navigate to your project folder
cd "path/to/ml-rag-system"

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate
```

### 2. Install Dependencies

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Verify Local Setup

We've organized our verification tools in the `tests/` directory.

```powershell
# Verify essential libraries
python tests/verify_installation.py
```

Expected output should show:
- ✅ PyTorch (CPU/GPU)
- ✅ Transformers
- ✅ Sentence-Transformers
- ✅ ChromaDB
- ✅ FastAPI

## Building your Knowledge Base

To make the RAG system useful, you need to populate it with technical data.

### 1. Fetch ArXiv Data
Downloads 50 technical abstracts related to Machine Learning.
```powershell
python scripts/fetch_data.py
```

### 2. Run Pipeline & Index
Processes the raw text into semantic chunks and stores them in ChromaDB.
```powershell
python -m src.data_processing.pipeline
python -m src.retrieval.indexer
```

## Running the API

Once indexed, start the server:
```powershell
python src/api/main.py
```

Access the interactive API documentation at: `http://localhost:8000/docs`

## Troubleshooting

### Persistence Issues
ChromaDB stores data in `data/chromadb`. If you want to reset your index, simply delete that folder and re-run the indexer.

### Memory Issues
If the LLM (Flan-T5) is too slow, ensure no other heavy applications are running. It is a CPU-friendly model, but still requires dedicated memory during inference.

### Missing Logs
All execution logs are now centralized in the `logs/` directory for easier debugging.
