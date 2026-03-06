# Quick Start

Get the app running locally in a few minutes.

## 1) Create and activate a virtual environment

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Mac/Linux

```bash
python -m venv .venv
source .venv/bin/activate
```

## 2) Install dependencies

```bash
pip install -r requirements.txt
```

## 3) Set up environment variables

Copy the sample file:

### Windows

```powershell
copy .env.example .env
```

### Mac/Linux

```bash
cp .env.example .env
```

Open `.env` and set your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

> You can still launch the app without an API key, but AI features will be limited.

## 4) Run the app

```bash
streamlit run main.py
```

Open: http://localhost:8501

## Quick verify checklist

- App opens in browser
- Sidebar inputs are visible
- Clicking **Analyze & Advise** shows metrics and charts
- If API key is set, AI recommendations and chatbot respond

## Common fixes

- If `streamlit` is not recognized, ensure your virtual environment is activated.
- If AI responses fail, confirm `GEMINI_API_KEY` is present in `.env`.
- If install fails, upgrade pip and retry:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
