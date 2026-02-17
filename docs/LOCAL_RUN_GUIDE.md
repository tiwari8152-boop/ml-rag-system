## ⚡ 1. One-Click Startup (Recommended)
You can start both the Backend and Frontend simultaneously using the automated PowerShell script:

```powershell
.\run_app.ps1
```
*This script will kill old processes, activate the environment, and open two separate windows for the servers.*

---

## 🟢 2. Prerequisites
- Python 3.10+
- Node.js (for UI)
- Virtual Environment (`venv`)

---

## 🚀 2. Start the Backend (FastAPI)
Open a terminal in the project root:

```bash
# 1. Activate the environment
.\venv\Scripts\activate

# 2. Set the Python Path (Windows)
$env:PYTHONPATH="."

# 3. Start the Server
python src/api/main.py
```
*The backend will be available at: **http://localhost:8000***

---

## 🎨 3. Start the Frontend (React/Vite)
Open a **new** terminal in the `ui` folder:

```bash
# 1. Navigate to UI
cd ui

# 2. Install dependencies (First time only)
npm install

# 3. Start the Dev Server
npm run dev -- --port 3000
```
*The UI will be available at: **http://localhost:3000***

---

## 🛠️ 4. Optional: Maintenance Commands

### Add New Data (Fetch from ArXiv)
```bash
python scripts/fetch_data.py
```

### Re-Index Documents (Clear & Rebuild Vector Store)
```bash
python scripts/data_prepare.py
```

### Run Evaluation Suite
```bash
python scripts/evaluate_model.py
```

### Generate Performance Plots
```bash
python scripts/generate_final_metrics_plots.py
```

---
> [!NOTE]
> Ensure port **8000** (Backend) and **3000** (Frontend) are not being used by other applications.
