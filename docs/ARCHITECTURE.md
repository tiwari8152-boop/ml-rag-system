# System Architecture

## Overview

The RAG (Retrieval-Augmented Generation) system consists of several core components working together to provide technical answers based on ArXiv research:

```mermaid
graph TD
    UserQuery[User Query] --> Embedder[Sentence-Transformers]
    Embedder --> VectorDB[ChromaDB]
    VectorDB --> Context[Retrieved Context]
    Context --> Generator["Phi-3 Mini (3.8B GGUF)"]
    Generator --> Answer["Technical Answer (Instruct Format)"]
```

## Component Details

### 1. Retrieval Engine
- **Embedding Model**: `sentence-transformers/all-MiniLM-L6-v2` (384-dimensional)
- **Vector DB**: ChromaDB (Local, persistent storage)
- **Data Source**: Technical abstracts fetched from the ArXiv API.
- **Indexing**: Documents are chunked into 1000-character segments with 100-character overlap for precision and context retention.
- **Search Strategy**: Hybrid Search (Semantic Vector + BM25-style Keyword Re-ranking).

### 2. Generator (LLM)
- **Model**: `Phi-3-mini-4k-instruct` (Quantized GGUF)
- **Backend**: `llama-cpp-python` (CPU-optimized inference)
- **Context Window**: 4,000 tokens (Allows for multi-document reasoning).
- **Prompting**: Uses Instruct-based formatting: `<|system|>\n...<|user|>\n...<|assistant|>`.

### 3. API Layer
- **Framework**: FastAPI
- **Docs**: Swagger/OpenAPI interactive documentation at `/docs`.
- **CORS**: Fully enabled for cross-origin integration.

### 4. Project Organization
- **Local-First**: All data, embeddings, and weights are stored in `data/` and `models/`.
- **Logic**: Decoupled between `src/retrieval` (finding facts) and `src/generation` (reasoning over facts).

---

This architecture is designed for high-performance research assistance on standard consumer hardware without cloud dependencies.
