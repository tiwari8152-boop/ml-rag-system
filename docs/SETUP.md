# Setup Guide - RAG System

## Prerequisites

- Python 3.10+
- Git
- 4GB RAM minimum (8GB recommended)
- 10GB disk space

## Installation Steps

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ml-rag-system.git
cd ml-rag-system
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python scripts/verify_installation.py
```

Expected output:
```
✅ PyTorch
✅ Hugging Face Transformers
✅ Sentence Transformers
✅ FastAPI
✅ Streamlit
✅ Weaviate Client
...
🎉 All installations successful!
```

### 5. Create Environment File

```bash
cp .env.example .env
# Edit .env with your configuration
```

### 6. Start Development

```bash
# Verify everything works
python scripts/verify_installation.py

# You're ready to start Week 1!
```

## Troubleshooting

### Issue: `pip install` fails
**Solution**: Ensure Python 3.10+ and pip is updated
```bash
python --version
pip install --upgrade pip
```

### Issue: Memory error during install
**Solution**: Install packages one by one
```bash
pip install torch
pip install transformers
# ... etc
```

### Issue: Git not found
**Solution**: Install Git from https://git-scm.com/

## Next Steps

See PROJECT_PLAN.md for Week 1 detailed tasks.
