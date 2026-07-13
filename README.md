# Thumbnail Generator

A Python-based service that generates AI-designed thumbnails from headshots and prompt text, uploads them to ImageKit, and tracks generation status with a job queue.

## Features

- 🎨 AI-driven thumbnail generation via OpenAI
- 📸 Headshot upload support for thumbnail personalization
- 🧩 Multiple style variants (up to 3 thumbnails per job)
- ☁️ Image uploads and delivery through ImageKit
- 🗄️ Job and thumbnail status tracking with SQLite
- 🔁 Streaming updates for job progress

## Tech Stack

### Backend

- **Framework**: FastAPI
- **Database**: SQLite through SQLModel
- **AI**: OpenAI image generation
- **Storage**: ImageKit
- **Server**: Uvicorn

### Frontend

- Placeholder folder exists; frontend is still in development

## Prerequisites

- Python 3.8+
- pip
- OpenAI API Key
- ImageKit credentials

## Installation

1. Clone the repository

```bash
cd "c:\My projects\Thumnailgenerator"
```

2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install backend dependencies

```bash
cd backend
pip install -r requirements.txt
```

4. Create a `.env` file inside `backend/`

```env
OPENAI_API_KEY=your_openai_api_key_here
IMAGEKIT_PRIVATE_KEY=your_imagekit_private_key
IMAGEKIT_PUBLIC_KEY=your_imagekit_public_key
IMAGEKIT_URL_ENDPOINT=your_imagekit_url_endpoint
```

## Running the API

```bash
cd backend
uvicorn main:app --reload
```

The API runs by default at `http://127.0.0.1:8000`.

## API Endpoints

All backend routes are served under the `/api` prefix.

### Upload a Headshot

```bash
POST /api/upload_headshot
Content-Type: multipart/form-data

file: <image file>
```

**Response**

```json
{
  "url": "https://..."
}
```

### Create a Thumbnail Job

```bash
POST /api/jobs
Content-Type: application/json

{
  "prompt": "Professional headshot with studio lighting",
  "num_thumbnails": 2,
  "headshot_url": "https://example.com/headshot.jpg"
}
```

**Notes**

- `num_thumbnails` must be between `1` and `3`

**Response**

```json
{
  "job_id": 1
}
```

### Get Job Status

```bash
GET /api/jobs/{job_id}
```

**Response**

```json
{
  "id": 1,
  "prompt": "Professional headshot with studio lighting",
  "num_thumbnails": 2,
  "headshot_url": "https://example.com/headshot.jpg",
  "status": "processing",
  "thumbnails": [
    {
      "id": 1,
      "style_name": "bold_dramatic",
      "status": "uploaded",
      "imagekit_url": "https://...",
      "variants": {
        "thumbnail": "https://..."
      }
    }
  ]
}
```

### Stream Job Events

```bash
GET /api/jobs/{job_id}/stream
```

This endpoint returns server-sent events for live thumbnail generation progress.

## Project Structure

```
Thumnailgenerator/
├── backend/
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── requirements.txt
│   ├── routes.py
│   ├── services/
│   │   ├── generator.py
│   │   ├── imagekit_service.py
│   │   └── openai_service.py
│   └── thumbnailbuilder.db        # generated after first run
├── frontend/
│   └── feif.txt                  # placeholder
└── README.md
```

## Notes

- The SQLite database file is created automatically when the app starts.
- The backend currently handles API and image generation workflows; frontend work is not yet implemented.

## Development

### Add dependencies

```bash
pip install <package>
pip freeze > requirements.txt
```

### Useful local docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Future Improvements

- User-facing frontend for job submission and results
- Authentication and API security
- More thumbnail styling options
- Better error handling and retry logic
- Batch job submission and admin dashboard
