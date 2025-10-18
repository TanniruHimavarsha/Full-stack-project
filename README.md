Multimodal Data Processing System
=================================

Full-stack app to upload text/image/audio/video, extract content, analyze with AI (Gemini), store in MongoDB, and export PDF.

Prerequisites
-------------
- Python 3.10+
- Node.js 18+
- MongoDB Atlas URI
- Gemini API key

Backend Setup
-------------
1. cd backend
2. Create and fill `.env` (see `.env.sample`).
3. Create venv and install deps:
   - Windows PowerShell:
     - `python -m venv .venv`
     - `.venv\\Scripts\\Activate.ps1`
     - `pip install -r requirements.txt`
4. Run API:
   - `uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload`

Frontend Setup
--------------
1. cd frontend
2. Copy `.env.sample` to `.env` and set `VITE_API_BASE_URL` (default http://localhost:8000)
3. Install and run:
   - `npm install`
   - `npm run dev`

Environment Variables
---------------------
Backend `.env`:
- SECRET_KEY
- ALGORITHM=HS256
- ACCESS_TOKEN_EXPIRE_MINUTES=60
- MONGO_URI
- MONGO_DB_NAME=multimodal_db
- GEMINI_API_URL=https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent
- GEMINI_API_KEY
- UPLOAD_FOLDER=uploads
- ALLOWED_EXTENSIONS=pdf,docx,pptx,txt,md,png,jpg,mp3,mp4
- HOST=0.0.0.0
- PORT=8000
- DEBUG=True

Frontend `.env`:
- VITE_API_BASE_URL=http://localhost:8000

Key Endpoints
-------------
- Auth: POST /auth/register, POST /auth/login, GET /auth/me
- Files: POST /upload, GET /files/{user_id}, GET /file/{file_id}, DELETE /file/{file_id}
- Processing: POST /process/{file_id}, /summarize/{file_id}, /keywords/{file_id}, /analyze/{file_id}
- Queries: POST /query, GET /queries/{user_id}
- Export: GET /export/pdf/{file_id}

Notes
-----
- Image OCR uses Tesseract; install Tesseract on your system if needed and ensure it's in PATH.
- Whisper and ffmpeg may require additional native installs for AV transcription.

