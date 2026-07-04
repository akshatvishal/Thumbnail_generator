# Thumbnail Generator

A powerful web application that automatically generates professional thumbnails from headshot images and text prompts using AI and advanced image processing.

## Features

- 🎨 **AI-Powered Thumbnail Generation** - Uses OpenAI API to generate thumbnail designs based on text prompts
- 📸 **Headshot Integration** - Process headshots and convert them into styled thumbnails
- 🎯 **Batch Processing** - Generate up to 3 thumbnail variations per job
- ☁️ **Cloud Storage** - ImageKit integration for reliable image hosting and delivery
- 🗄️ **Job Management** - Track thumbnail generation jobs with status updates
- 🔒 **Robust Error Handling** - Built-in error tracking and reporting

## Tech Stack

### Backend

- **Framework**: FastAPI - Modern, fast Python web framework
- **ORM**: SQLModel - SQL toolkit with Pydantic models
- **Database**: SQLite - Lightweight, file-based database
- **API Integration**:
  - OpenAI API - For AI-powered thumbnail generation
  - ImageKit API - For image storage and processing
- **Server**: Uvicorn - ASGI server

### Frontend

- (In development)

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- API Keys:
  - OpenAI API Key
  - ImageKit API credentials (Private Key, Public Key, URL Endpoint)

## Installation

### 1. Clone the Repository

```bash
cd c:\My projects\Thumnailgenerator
```

### 2. Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the backend directory with:

```
OPENAI_API_KEY=your_openai_api_key_here
IMAGEKIT_PRIVATE_KEY=your_imagekit_private_key
IMAGEKIT_PUBLIC_KEY=your_imagekit_public_key
IMAGEKIT_URL_ENDPOINT=your_imagekit_url_endpoint
```

## Usage

### Running the Server

```bash
cd backend
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### API Endpoints

#### Create a Thumbnail Job

```bash
POST /jobs
Content-Type: application/json

{
  "prompt": "Professional headshot with blue background",
  "num_thumbnail": 2,
  "headshot_url": "https://example.com/headshot.jpg"
}
```

**Response:**

```json
{
  "id": "unique-job-id",
  "prompt": "Professional headshot with blue background",
  "num_thumbnail": 2,
  "headshot_url": "https://example.com/headshot.jpg",
  "status": "pending",
  "created_at": "2024-01-15T10:30:00Z",
  "thumbnail": []
}
```

#### Get Job Status

```bash
GET /jobs/{job_id}
```

#### List All Jobs

```bash
GET /jobs
```

## Project Structure

```
Thumnailgenerator/
├── backend/
│   ├── main.py              # FastAPI application entry point
│   ├── models.py            # SQLModel database models
│   ├── config.py            # Configuration and environment variables
│   ├── requirements.txt      # Python dependencies
│   └── thumbnailbuilder.db  # SQLite database (generated)
├── frontend/                # Frontend application (in development)
└── README.md               # This file
```

### Models

#### Job

Represents a thumbnail generation request

- `id`: Unique job identifier
- `prompt`: Text description for thumbnail style
- `num_thumbnail`: Number of thumbnail variations (1-3)
- `headshot_url`: URL of the source headshot image
- `status`: Current job status (pending, processing, completed, failed)
- `created_at`: Job creation timestamp
- `thumbnail`: Related thumbnail records

#### Thumbnail

Represents a generated thumbnail from a job

- `id`: Unique thumbnail identifier
- `job_id`: Reference to parent job
- `style_name`: Name/description of the thumbnail style
- `status`: Thumbnail status (pending, completed, failed)
- `error_message`: Error details if generation failed
- `created_at`: Creation timestamp

## API Documentation

Once the server is running, visit:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Development

### Database Operations

The SQLite database is automatically created on first run at `thumbnailbuilder.db`

### Adding New Dependencies

```bash
pip install package-name
pip freeze > requirements.txt
```

## Future Enhancements

- [ ] Frontend UI for job submission and tracking
- [ ] Webhook support for job completion notifications
- [ ] Advanced image filtering and effects
- [ ] Batch API endpoints
- [ ] Authentication and authorization
- [ ] Rate limiting
- [ ] Caching layer for frequently generated thumbnails

