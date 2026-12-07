# AI Meeting Minutes

A local-first AI application that transforms meeting recordings into transcripts and structured meeting minutes using speech recognition and a locally hosted language model.

## Features

- Upload meeting audio recordings.
- Transcribe audio locally using Hugging Face Whisper.
- Monitor transcription progress.
- Review and edit generated transcripts.
- Generate structured meeting minutes using Ollama.
- Extract discussion points, decisions, and action items.
- Export meeting minutes as Markdown.


## Screenshots

### Dashboard
![MeetMind Dashboard](docs/screenshots/dashboard.png)

### Meeting Details
![Meeting Details](docs/screenshots/meeting-details.png)

## Tech Stack

### Frontend

- React 19
- TypeScript
- Vite
- Tailwind CSS 4
- Redux Toolkit and RTK Query
- React Router

### Backend

- Python
- FastAPI
- Pydantic
- Hugging Face Transformers
- PyTorch
- FFmpeg

### AI Models

- **Speech recognition:** `openai/whisper-small`
- **Meeting minutes generation:** `llama3.2:latest` through Ollama

All AI inference runs locally. The application does not require a cloud-based AI API.

## Architecture

```text
ai-meeting-minutes/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   ├── providers/
│   │   │   ├── generation/
│   │   │   └── transcription/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── workers/
│   ├── storage/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   ├── features/
│   │   └── routes/
│   ├── .env.example
│   └── package.json
│
└── README.md
```

## Prerequisites

Install the following before running the application:

- Python version compatible with the pinned PyTorch dependencies.
- Node.js and npm.
- [FFmpeg](https://ffmpeg.org/)
- [Ollama](https://ollama.com/)

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd ai-meeting-minutes
```

### 2. Set up Ollama

Install Ollama and download the configured model:

```bash
ollama pull llama3.2:latest
```

Make sure Ollama is running and verify the model:

```bash
ollama list
```

The backend connects to Ollama at:

```text
http://localhost:11434
```

### 3. Set up the backend

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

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

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Ensure FFmpeg is installed and accessible through your system PATH.

Start the backend:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- API: http://localhost:8000
- Swagger documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/api/v1/health

### 4. Set up the frontend

Open a separate terminal from the repository root:

```bash
cd frontend
```

Install dependencies:

```bash
npm ci
```

Create your local environment file.

**Windows (Git Bash):**

```bash
cp .env.example .env
```

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

The environment configuration:

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

Start the development server:

```bash
npm run dev
```

The frontend will be available at:

http://localhost:5173

## API Endpoints

All endpoints are prefixed with `/api/v1`.

| Method | Endpoint                                        | Description                |
| ------ | ----------------------------------------------- | -------------------------- |
| POST   | `/meetings/`                                    | Upload a meeting recording |
| GET    | `/meetings/{id}/status`                         | Get transcription status   |
| GET    | `/meetings/{id}/transcript`                     | Retrieve transcript        |
| PUT    | `/meetings/{id}/transcript`                     | Update transcript          |
| POST   | `/meetings/{id}/minutes`                        | Generate meeting minutes   |
| GET    | `/meetings/{id}/minutes`                        | Retrieve meeting minutes   |
| GET    | `/meetings/{id}/minutes/export?format=markdown` | Export minutes as Markdown |

## Audio Processing

Supported audio formats:

- MP3
- WAV
- M4A
- OGG
- FLAC

Maximum upload size: **100 MB**.

Audio is converted using FFmpeg to mono, 16 kHz, 32-bit floating-point audio before transcription.

The current Whisper implementation explicitly uses English transcription.

## Current Limitations

This is an MVP, and some capabilities are intentionally simplified:

- Meeting metadata, transcripts, and generated minutes are stored in memory. They are lost when the backend restarts.
- Uploaded audio files are stored locally under `backend/storage/audio/`.
- Audio files are not automatically deleted when the backend restarts.
- Transcription is currently configured for English.
- There is no user authentication or multi-user support.
- There is no database or persistent meeting history.

## Development

### Frontend

```bash
npm run lint
npm run build
```

### Backend

Run the backend from the `backend` directory with its virtual environment activated:

```bash
uvicorn app.main:app --reload
```

## Privacy

The application is designed around local processing:

- Audio recordings are processed locally.
- Whisper runs through local Hugging Face Transformers.
- Meeting minutes are generated using a locally hosted Ollama model.
- No external AI API is required.

Model downloads require an internet connection initially. Once downloaded, model inference runs locally.
