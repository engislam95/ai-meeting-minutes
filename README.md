## Backend Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.14
- [FFmpeg](https://ffmpeg.org/)
- [Ollama](https://ollama.com/)

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd ai-meeting-minutes
```

### 2. Create a Python virtual environment

Navigate to the backend directory:

```bash
cd backend
```

Create the environment:

```bash
python -m venv .venv
```

Activate it:

**Windows (Git Bash):**

```bash
source .venv/Scripts/activate
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Set up Ollama

Download the required LLM:

```bash
ollama pull llama3.2
```

Make sure Ollama is running. If it isn't already running as a background service, start it:

```bash
ollama serve
```

Verify the installed model:

```bash
ollama list
```

### 5. Start the FastAPI server

From the `backend` directory, with the virtual environment activated:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

- API: http://localhost:8000
- Interactive API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/api/v1/health

### Development Notes

- The Python virtual environment (`.venv`) is intentionally excluded from Git.
- Install dependencies using `requirements.txt` after creating your own environment.
- Uploaded audio files are stored locally under `backend/storage/audio/` and excluded from Git.
- Ollama runs separately from the FastAPI application.
- Model weights are downloaded locally and are not included in the repository.
