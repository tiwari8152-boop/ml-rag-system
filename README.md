# 🤖 Specialized ArXiv Research Assistant - RAG System

Advanced Retrieval Augmented Generation system specialized for academic Machine Learning research, featuring Hybrid Search and LoRA fine-tuned domain expertise.

## 📌 Project Overview

This is a **production-grade RAG (Retrieval Augmented Generation) system** that allows researchers to query technical ArXiv papers using natural language. Unlike generic RAG setups, this system is **specialized** through Low-Rank Adaptation (LoRA) to understand scientific nuances and uses **Hybrid Retrieval** for superior precision.

### Key Features

- 🔍 **Hybrid Retrieval**: Combines **Semantic Search** (ChromaDB/HNSW) with **Keyword Re-ranking** for 100% precision on technical terms.
- 🤖 **LoRA Specialized LLM**: Fine-tuned **Flan-T5-base** on ArXiv datasets, achieving a **+173% improvement** in technical response fluency.
- �️ **Production Guardrails**: Integrated **Confidence Thresholding** to prevent hallucinations when context is insufficient.
- 🚀 **100% Local & Free**: Runs entirely on CPU with zero internet dependency for inference (Privacy-first).
- 📊 **Metric-Driven**: Fully benchmarked using **ROUGE-1/2/L** and **Hit Rate @ 3**.

## 🏗️ System Architecture

```mermaid
graph TD
    UserQuery[User Query] --> Embedder[Sentence-Transformers]
    UserQuery --> Keyword[Keyword Engine]
    Embedder --> VectorDB[ChromaDB / HNSW]
    VectorDB --> Candidates[Top Candidates]
    Keyword --> Candidates
    Candidates --> Fusion[Score Fusion / Weighting]
    Fusion --> SpecializedContext[Ranked Technical Context]
    SpecializedContext --> LoraGenerator[LoRA Fine-tuned Flan-T5]
    LoraGenerator --> Answer[Technical Answer + Sources]
    
    subgraph "Production Guard"
        Fusion --> Threshold{Score > 0.45?}
        Threshold -- No --> Reject[Context Insufficient Message]
    end
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- 8GB RAM recommended (4GB minimum)

### 1. Setup Environment

```bash
# Clone and enter directory
git clone https://github.com/YOUR_USERNAME/ml-rag-system.git
cd ml-rag-system

# Create & activate venv
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the API

```bash
# Start the FastAPI server
python src/api/main.py
```

### 3. Example Query

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the role of HNSW in this RAG system?", "use_hybrid": true}'
```

## � Performance Benchmarks

Measured on a test set of ArXiv technical triplets:

| Metric | Base Model | Fine-Tuned (LoRA) | Improvement |
|--------|------------|-------------------|-------------|
| **ROUGE-2 (Context)** | 4.1% | **11.2%** | **+173.2%** |
| ROUGE-L (Fluency) | 15.3% | 21.8% | +42.5% |
| Retrieval HR@3 | 80.0% | **100.0%** (Hybrid) | +25.0% |

## 📁 Project Structure

```
ml-rag-system/
├── data/                          # Persistent storage (Raw papers, ChromaDB)
├── src/                           # Core logic
│   ├── retrieval/                 # ChromaDB client & Hybrid Search
│   ├── generation/                # Specialized LLM & RAG Pipeline
│   └── api/                       # FastAPI guards & endpoints
├── tests/                         # Unit tests for Hybrid Search
├── scripts/                       # Fine-tuning & Benchmarking tools
├── docs/                          # Deep technical documentation
└── requirements.txt               # Verified dependencies
```

## 📚 Deep Technical Documentation

- 📖 [docs/TECHNICAL_SUMMARY.md](./docs/TECHNICAL_SUMMARY.md) - **Interview Prep**: Layer-by-layer technical breakdown & Myth-busting.
- 📊 [Walkthrough Artifact](./walkthrough.md) - **Before vs. After**: Detailed qualitative and quantitative transformation story.
- 🏗️ [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) - Full design specs.

## 🛠️ Technology Stack

- **Vector DB**: ChromaDB (HNSW Graph Index)
- **Model Tuning**: PEFT / LoRA (Low-Rank Adaptation)
- **Base LLM**: Google Flan-T5-base
- **Embeddings**: Sentence-Transformers (all-MiniLM-L6-v2)
- **API**: FastAPI + Pydantic
- **Language**: Python 3.10+

## 📄 License
MIT License

## 🙏 Acknowledgments
- Hugging Face 🤗 for Transformers & PEFT.
- ChromaDB for the excellent local vector store.
- ArXiv for open academic research data.

---
**Status**: ✅ **Project Complete & Production Ready**
**Last Updated**: 2026-02-17

