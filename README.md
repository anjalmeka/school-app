# School App (Web UI + Backend)

A school management web app with Flask API and Excel storage.

## Quick start

1. Open PowerShell in the `school-app` folder.
2. Run:

```powershell
.\start.ps1
```

3. Open your browser (Edge, Chrome, etc.) and go to:

```
http://127.0.0.1:5000
```

> **Tip:** Use `http://127.0.0.1:5000` instead of opening `frontend/index.html` as a file, so the UI can talk to the API.

## Manual backend start

```powershell
cd backend
pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Project structure

- `backend/app.py` - Flask API and web UI server
- `backend/requirements.txt` - Python dependencies
- `backend/data/school_data.xlsx` - Excel data store (auto-created)
- `frontend/index.html` - Dashboard UI (served by Flask at `/`)
- `start.ps1` - One-command launcher

## Features

- Home dashboard with summary cards
- Students, marks, calendar, holidays, fee modules
- Instant UI refresh after submit/edit/delete
- Auto-save to Excel on every update

## Excel file

All data is saved to one file:

- `backend/data/school_data.xlsx`

If the file is open in Excel, close it or use **Data → Refresh All** to see latest values after UI changes.
