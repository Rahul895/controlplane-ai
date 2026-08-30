# ControlPlane AI

Complete frontend + backend demo for an AI governance/control-plane project.

## Frontend
```powershell
cd frontend
npm install
npm run dev
```
Open the Vite URL, normally http://localhost:5173.

## Backend
Open a second terminal:
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
Health: http://127.0.0.1:8000/health

The frontend has a demo fallback, so it displays even when the backend is not running. When the FastAPI server is running, the Run Evaluation button uses `/api/evaluate`.

## Architecture
React/Vite Dashboard -> FastAPI -> PII/Safety/Hallucination Detectors -> Risk Engine -> Decision/Policy Engine -> ALLOW / REVIEW / BLOCK.
