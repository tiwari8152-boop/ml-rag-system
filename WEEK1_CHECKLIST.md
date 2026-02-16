# WEEK 1 - DETAILED CHECKLIST & TASKS

**Start Date:** 2026-02-17  
**End Date:** 2026-02-23  
**Time Allocation:** 12-15 hours  
**Status:** 🚀 IN PROGRESS

---

## ✅ COMPLETED TASKS (Today)

- [x] Created project directory structure
  - [x] data/ (raw, processed, documents, embeddings)
  - [x] src/ (data_processing, retrieval, generation, evaluation, api)
  - [x] models/ (embeddings, llm, checkpoints)
  - [x] notebooks/, tests/, docs/, scripts/, deployment/, monitoring/

- [x] Created core configuration files
  - [x] .gitignore (Python, data, models, IDE)
  - [x] requirements.txt (50+ packages)
  - [x] .env.example (template for environment variables)
  - [x] README.md (comprehensive project overview)
  - [x] PROJECT_PLAN.md (full 12-week timeline)

- [x] Created documentation
  - [x] docs/ARCHITECTURE.md (system design)
  - [x] docs/SETUP.md (installation guide)

- [x] Created utility scripts
  - [x] scripts/verify_installation.py (check dependencies)

- [x] Initialized version control
  - [x] git init (repository initialized)
  - [x] First commit with all foundation files

---

## 📋 REMAINING WEEK 1 TASKS

### DAYS 1-2: Environment Setup (COMPLETED ✓)

- [x] Create project structure
- [x] Initialize Git repository
- [x] Create Python virtual environment
- [x] Configure Git (user, email)
- [x] Create all foundational files

**Time Spent:** 4 hours  
**Next:** Connect to GitHub

---

### DAYS 3-4: GitHub Setup (NEXT)

**Tasks:**
1. Create GitHub repository
   - Go to https://github.com/new
   - Create repo: "ml-rag-system"
   - Don't initialize with README (we have one)
   - Choose MIT License (recommended)
   - Click "Create repository"

2. Connect local to GitHub
   ```bash
   cd "C:\Users\RINKU KUMARI\Documents\ML Project\ml-rag-system"
   git remote add origin https://github.com/YOUR_USERNAME/ml-rag-system.git
   git branch -M main
   git push -u origin main
   ```

3. Verify on GitHub
   - Check repository is public
   - Verify all files are there
   - Check README displays correctly

**Time:** 1-2 hours  
**Status:** Ready to start

---

### DAYS 5-7: Install Dependencies & First Run

**Tasks:**
1. Activate virtual environment
   ```bash
   cd "C:\Users\RINKU KUMARI\Documents\ML Project\ml-rag-system"
   .\venv\Scripts\activate
   ```

2. Install all dependencies (may take 10-15 mins)
   ```bash
   pip install -r requirements.txt
   ```
   
   Note: If any package fails, install individually:
   ```bash
   pip install torch
   pip install transformers
   # etc...
   ```

3. Verify installation
   ```bash
   python scripts/verify_installation.py
   ```
   
   Expected output:
   ```
   ✅ PyTorch
   ✅ Transformers
   ✅ Sentence Transformers
   ✅ FastAPI
   ✅ Streamlit
   ... (all should be green checkmarks)
   
   🎉 All installations successful!
   ```

**Time:** 2-3 hours (mostly waiting for downloads)  
**Status:** To do

---

### DAYS 8-14: Data Preparation & EDA

**Tasks:**

1. Download datasets (Day 8-9)
   - Create `scripts/download_data.py`
   - Download Wikipedia articles (100-200)
   - Download ArXiv papers (50-100)
   - Create synthetic documents (100-200)
   - Total: ~400-500 documents
   - Save to `data/raw/`

2. Initial Exploration (Day 10-11)
   - Create Jupyter notebook: `notebooks/01_eda.ipynb`
   - Load and analyze each dataset
   - Calculate:
     - Document count by source
     - Length statistics (min, max, mean, median)
     - Token counts
   - Create visualizations
   - Check data quality

3. Data Cleaning & Chunking (Day 12-13)
   - Create `src/data_processing/pipeline.py`
   - Implement text cleaning functions
   - Implement document chunking (512 tokens, 20% overlap)
   - Create metadata for chunks
   - Save processed chunks to `data/processed/`

4. Evaluation Set Creation (Day 14)
   - Generate 100 Q&A pairs from documents
   - Save to `data/evaluation/`
   - Create simple evaluation script

**Time:** 6-8 hours  
**Status:** To do

---

## 📊 WEEK 1 SUMMARY TABLE

| Task | Duration | Status | Deliverable |
|------|----------|--------|-------------|
| Setup & Git | 4 hrs | ✅ Complete | Project structure, venv, git |
| GitHub | 1-2 hrs | ⏳ Pending | Public repository |
| Install Deps | 2-3 hrs | ⏳ Pending | All packages installed |
| Data Download | 2-3 hrs | ⏳ Pending | 400+ raw documents |
| EDA | 2-3 hrs | ⏳ Pending | Analysis notebook |
| Data Pipeline | 3-4 hrs | ⏳ Pending | Chunked documents |
| **TOTAL** | **12-15 hrs** | **In Progress** | **Ready for Week 2** |

---

## 🎯 SUCCESS CRITERIA FOR WEEK 1

- [ ] Project structure created and organized
- [ ] Git repository initialized locally
- [ ] GitHub repository created and connected
- [ ] All files pushed to GitHub
- [ ] Virtual environment created
- [ ] All dependencies installed
- [ ] Verification script runs successfully
- [ ] 400+ documents downloaded
- [ ] Data cleaning pipeline working
- [ ] Documents chunked into segments
- [ ] 100 Q&A pairs generated
- [ ] All data saved in proper folders
- [ ] README verified on GitHub
- [ ] At least 5 commits made to GitHub

---

## 🚨 COMMON ISSUES & FIXES

### Issue: Virtual environment not activating
```bash
# Try full path
C:\Users\RINKU KUMARI\Documents\ML Project\ml-rag-system\venv\Scripts\activate
```

### Issue: `pip install` fails with permission error
```bash
# Use --user flag
pip install --user -r requirements.txt
```

### Issue: Python not found
```bash
# Check Python installed
python --version
# May need to use python3 instead
python3 -m venv venv
```

### Issue: Git command not found
```bash
# Install Git from https://git-scm.com/
# Restart terminal after installation
```

### Issue: Large files slow to download
```bash
# Libraries like torch are ~3GB
# This is normal, be patient
# Can cancel and retry if connection drops
```

---

## 📝 DAILY LOG

### Day 1 (2026-02-17)
- ✅ Project structure created
- ✅ Git initialized
- ✅ Foundation files created
- ✅ First commit made
- **Time:** 4 hours
- **Next:** Connect to GitHub

---

## 🔗 USEFUL COMMANDS

```bash
# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Verify setup
python scripts/verify_installation.py

# Check git status
git status

# Make a commit
git add .
git commit -m "Your message"

# Push to GitHub
git push origin main

# Create a new branch
git checkout -b feature/feature-name

# Switch branches
git checkout main
```

---

## 📚 LEARNING FOR WEEK 1

**Read/Watch:**
- [ ] RAG Explainer Blog (30 mins)
- [ ] What are Vector Databases (20 mins)
- [ ] Embeddings Explained (30 mins)

**Key Concepts:**
- [ ] Understand what RAG is
- [ ] Know why vector databases are useful
- [ ] Understand embeddings basics
- [ ] Know document chunking strategies

---

## 🎓 REFLECTION NOTES

Use this space to note:
- What you learned
- What was easy
- What was hard
- Questions to ask
- Insights

---

**Current Status: 🚀 Week 1 Setup Complete!**

**Next: Connect to GitHub and install dependencies**

