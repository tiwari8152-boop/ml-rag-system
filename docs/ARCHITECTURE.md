# System Architecture

## Overview

The RAG (Retrieval-Augmented Generation) system consists of several core components working together to provide technical answers based on ArXiv research:

```mermaid
graph TD
    UserQuery[User Query] --> Embedder[Sentence-Transformers]
    Embedder --> VectorDB[ChromaDB]
    VectorDB --> Context[Retrieved Context]
    Context --> Generator[Flan-T5 LLM]
    Generator --> Answer[Technical Answer + Sources]
```

## Component Details

### 1. Retrieval Engine
- **Embedding Model**: `sentence-transformers/all-MiniLM-L6-v2` (384-dimensional)
- **Vector DB**: ChromaDB (Local, persistent storage)
- **Data Source**: Technical abstracts fetched from the ArXiv API.
- **Indexing**: Documents are chunked into 500-character segments with 50-character overlap.

### 2. Generator (LLM)
- **Model**: `google/flan-t5-base`
- **Type**: Local Seq2Seq model, instruction-tuned.
- **Inference**: CPU-optimized (runs locally without API keys).
- **Prompting**: Uses a structured RAG template to ground answers in retrieved context.

### 3. API Layer
- **Framework**: FastAPI
- **Docs**: Swagger/OpenAPI interactive documentation at `/docs`.
- **Concurrency**: Asyncio for efficient request handling.

### 4. Project Organization
- **Relocated Tests**: All verification and testing scripts are now in the `tests/` directory.
- **Relocated Logs**: Execution logs are stored in the `logs/` directory.
- **Maintenance**: `scripts/` contains tools for ArXiv data collection.

---

This architecture is designed for 100% local operation, ensuring full privacy and zero operational costs.
