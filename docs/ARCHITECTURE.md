# System Architecture

## Overview

The RAG system consists of 6 main components working together:

```
[User Input]
    ↓
[Retrieval Engine] → Searches vector DB
    ↓
[Document Ranking] → Reranks results
    ↓
[Prompt Builder] → Creates context
    ↓
[LLM Generation] → Generates answer
    ↓
[Quality Checks] → Validates output
    ↓
[API Response] → Returns to user
```

## Component Details

### 1. Retrieval Engine
- **Embedding Model**: sentence-transformers/all-MiniLM-L6-v2 (384-dim)
- **Vector DB**: Weaviate (10K+ documents)
- **Search Type**: Semantic + BM25 hybrid
- **Latency**: <200ms for top-50

### 2. Document Ranking
- **Reranker**: cross-encoder/mmarco-MiniLMv2-L12-H384-v1
- **Selection**: Top 5 from top-50
- **Method**: Cross-encoder scoring

### 3. Fine-tuned LLM
- **Base Model**: Llama 2 7B Chat
- **Fine-tuning**: LoRA (0.1% parameters)
- **Training Data**: 500-1000 Q&A pairs
- **Quantization**: INT8 for 4x smaller

### 4. Quality Checks
- Faithfulness verification
- Citation extraction
- Confidence scoring
- Hallucination detection

### 5. API Layer
- FastAPI for REST endpoints
- Async processing
- Caching (Redis)
- Rate limiting

### 6. Monitoring
- Prometheus metrics
- Grafana dashboards
- ELK logging
- Performance tracking

---

See PROJECT_PLAN.md for detailed timeline.
