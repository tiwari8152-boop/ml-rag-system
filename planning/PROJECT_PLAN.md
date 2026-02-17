# 🚀 TECHNICAL RAG SYSTEM - PROJECT ROADMAP

**Project:** Domain-Specific Research Assistant (ArXiv Knowledge Base)  
**Implementation:** Local ChromaDB + Google Flan-T5  
**Last Updated:** 2026-02-17

---

## 📌 PROJECT STATUS

We have successfully built the core RAG engine using 100% free and local components.

### Completed Milestones
- [x] **Local Environment**: Windows-optimized setup with `venv`.
- [x] **Vector Storage**: ChromaDB integration for semantic search.
- [x] **Free Inference**: Flan-T5 local generator (No API keys).
- [x] **Domain Data**: Automated ArXiv technical abstract fetcher.
- [x] **API Layer**: FastAPI endpoints for technical querying.
- [x] **Organization**: Centralized `logs/` and `tests/` structure.

---

## 🏗️ UPDATED ARCHITECTURE

- **Retrieval Engine**: Sentence-Transformers + ChromaDB.
- **Generation Model**: Google Flan-T5-base.
- **Domain Focus**: AI/ML Academic Research (ArXiv).
- **Environment**: Fully Local (CPU-only support).

---

## 📅 UPCOMING PHASE: FINE-TUNING

Now that the RAG pipeline is stable, we are moving towards injecting deeper domain behavior via fine-tuning.

### Goal: Technical Specialization
1. **Synthetic Data Generation**: Using the RAG system to generate technical Q&A pairs from ArXiv chunks.
2. **LoRA Fine-tuning**: Fine-tuning Flan-T5 on the technical dataset to improve academic tone and accuracy.
3. **Evaluation**: Measuring the delta between the base model and the specialized domain model.

---

## 📁 REFACTORED STRUCTURE

```
ml-rag-system/
├── data/                          # Large technical datasets
├── src/                           # Core logic (pipelines, RAG, API)
├── tests/                         # Moved from scripts/ for better organization
├── logs/                          # All system and debugging logs
├── scripts/                       # Fetchers and migration tools
└── docs/                          # Architecture and setup guides
```

---

*This plan is now synchronized with the current implementation state.*
