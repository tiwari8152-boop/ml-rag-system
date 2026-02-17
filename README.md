# 🤖 Enterprise Knowledge Assistant - RAG System

Advanced Retrieval Augmented Generation system for querying company documents with AI-powered natural language understanding.

## 📌 Project Overview

This is a **production-grade RAG (Retrieval Augmented Generation) system** that enables employees to query thousands of internal company documents using natural language and receive accurate, cited answers instantly.

### Key Features

- 🔍 **Semantic Search**: Powered by **ChromaDB** for local, persistent vector storage.
- 🤖 **Local LLM**: Integrated with **Flan-T5-base** from Google for free, local inference.
- 🔗 **Scientific Knowledge**: Seeded with real-world technical data from **ArXiv**.
- 🚀 **Fast Inference**: Runs entirely on your CPU with no external API dependencies.
- 🎯 **Domain-Specific**: Optimized for technical and academic question-answering.

## 🎯 Problem Statement

Companies waste **30+ minutes daily** per employee searching for information scattered across:
- PDFs and documents
- Wikis and knowledge bases
- Email archives
- Previous conversations

**Solution**: Single intelligent assistant that searches all documents and provides accurate answers.

## 🏗️ System Architecture

```mermaid
graph TD
    UserQuery[User Query] --> Embedder[Sentence-Transformers]
    Embedder --> VectorDB[ChromaDB]
    VectorDB --> Context[Retrieved Context]
    Context --> Generator[Flan-T5 LLM]
    Generator --> Answer[Technical Answer + Sources]
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Git
- 4GB RAM minimum (8GB recommended)

### 1. Clone & Setup

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/ml-rag-system.git
cd ml-rag-system

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Verify Installation

```bash
python scripts/verify_installation.py
```

### 3. Run Demo

```bash
# Start the system
python main.py

# In another terminal, try a query
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is our remote work policy?"}'
```

## 📁 Project Structure

```
ml-rag-system/
├── data/                          # Persistent storage
│   ├── raw/                       # Technical ArXiv abstracts
│   ├── processed/                 # Tokenized chunks
│   └── chromadb/                  # Local vector database files
├── src/                           # Core Source Code
│   ├── data_processing/           # Fetchers & Preprocessors
│   ├── retrieval/                 # ChromaDB client & Search logic
│   ├── generation/                # Flan-T5 & RAG Pipeline
│   └── api/                       # FastAPI endpoints
├── tests/                         # Relocated verification & test scripts
├── logs/                          # Execution and debugging logs
├── scripts/                       # Maintenance & data collection scripts
├── requirements.txt               # Dependencies
└── README.md                      # Project overview
```

## 📚 Documentation

- [planning/PROJECT_PLAN.md](./planning/PROJECT_PLAN.md) - Complete 12-week implementation plan
- [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) - System design details
- [docs/SETUP.md](./docs/SETUP.md) - Detailed setup guide
- [docs/API.md](./docs/API.md) - API reference
- [docs/LEARNING_NOTES.md](./docs/LEARNING_NOTES.md) - Concepts & learning resources

## 🚀 Getting Started

### Week 1: Setup & Data Preparation
- [x] Environment setup
- [x] Project structure created
- [ ] Python dependencies installed (next step)
- [ ] Data downloaded
- [ ] Initial exploration

See [planning/PROJECT_PLAN.md](./planning/PROJECT_PLAN.md) for detailed week-by-week breakdown.

## 🛠️ Technology Stack

- **Backend**: FastAPI
- **LLM**: Google Flan-T5-base (Stored locally in `models/`)
- **Embeddings**: all-MiniLM-L6-v2 (Stored locally in `models/`)
- **Vector DB**: ChromaDB (Embedded/Persistent)
- **Data Source**: ArXiv API
- **ML Framework**: PyTorch, Hugging Face Transformers

## 📊 Performance Targets

| Metric | Target |
|--------|--------|
| Retrieval Precision@5 | >85% |
| Answer Accuracy | >80% |
| Hallucination Rate | <2% |
| End-to-End Latency | <3 seconds |
| API Uptime | 99.9%+ |
| Throughput | 10+ queries/sec |

## 💰 Cost

**100% FREE**
- Data: Wikipedia, ArXiv, GitHub (open-source)
- Models: Open-source (Llama 2, Mistral)
- Infrastructure: Your machine or free cloud credits

## 🔍 Example Usage (Python Client)

```python
import requests

# Query the API
response = requests.post(
    "http://localhost:8000/query",
    json={"query": "What is GTS and how does it relate to inference-time scaling?"}
)

result = response.json()
print(f"ANSWER: {result['answer']}")
print(f"SOURCES: {[s['metadata']['filename'] for s in result['sources']]}")
```

## 📈 Learning Objectives

By completing this project, you'll master:

### ML/AI Concepts
- ✅ Embeddings & semantic search
- ✅ Vector databases
- ✅ Large Language Models (LLMs)
- ✅ Fine-tuning techniques (LoRA)
- ✅ Prompt engineering
- ✅ Hallucination detection
- ✅ Evaluation metrics for generation

### Engineering Skills
- ✅ Production ML systems
- ✅ REST API design (FastAPI)
- ✅ Database design & optimization
- ✅ Caching strategies
- ✅ Docker containerization
- ✅ Monitoring systems
- ✅ CI/CD pipelines

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test suite
pytest tests/unit/
```

## 📝 Development Workflow

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and test locally
3. Commit with clear messages: `git commit -m "Add feature description"`
4. Push: `git push origin feature/your-feature`
5. Create pull request

## 🐛 Troubleshooting

See [docs/TROUBLESHOOTING.md](./docs/TROUBLESHOOTING.md) for:
- Memory issues
- Slow inference
- Low retrieval quality
- Hallucinations
- Docker issues
- Database problems

## 📚 Resources

- [RAG Explained](https://huggingface.co/blog/retrieval-augmented-generation)
- [Weaviate Documentation](https://weaviate.io/developers/weaviate)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/)
- [HuggingFace Transformers](https://huggingface.co/transformers/)
- [LoRA Fine-tuning](https://huggingface.co/blog/peft)

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request
4. Ensure tests pass

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

Built with:
- Hugging Face 🤗 for transformers
- Weaviate for vector database
- FastAPI for API framework
- OpenAI for inspiration

## 📞 Support

- 📧 Email: your-email@example.com
- 🐙 GitHub Issues: [Report Issues](https://github.com/YOUR_USERNAME/ml-rag-system/issues)
- 💬 Discussions: [Start Discussion](https://github.com/YOUR_USERNAME/ml-rag-system/discussions)

---

**Status**: 🚀 Week 1 - Project Setup In Progress

**Last Updated**: 2026-02-17

**Next Phase**: Week 2 - Data Acquisition & EDA

