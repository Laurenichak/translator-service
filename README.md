# Translation Service

A production-ready REST API service for translating between Hebrew↔Russian and English→Hebrew using HelsinkiNLP MarianMT models via HuggingFace Transformers.

**Repository:** [https://github.com/Laurenichak/translator-service](https://github.com/Laurenichak/translator-service)

## Features

- **Supported Language Pairs:**
  - Hebrew → Russian (he-ru)
  - English → Hebrew (en-he)

- **REST API** built with FastAPI
- **Dockerized** for easy deployment
- **Production-ready** with proper error handling, validation, and documentation

## Prerequisites

- Docker (for running the service)
- Python 3.11+ (for local development)

## Quick Start

### Using Docker

1. **Build the Docker image:**
   ```bash
   docker build -t translation-service .
   ```

2. **Run the container:**
   ```bash
   docker run -p 8000:8000 translation-service
   ```

   The service will be available at `http://localhost:8000`

3. **Access the API documentation:**
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

## API Usage

### Translate Text

**Endpoint:** `POST /api/v1/translate`

**Request Body:**
```json
{
  "text": "שלום עולם",
  "source_lang": "he",
  "target_lang": "ru"
}
```

**Response:**
```json
{
  "translated_text": "Привет мир",
  "source_lang": "he",
  "target_lang": "ru"
}
```

### Example Requests

**Hebrew to Russian:**
```bash
curl -X POST "http://localhost:8000/api/v1/translate" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "שלום",
    "source_lang": "he",
    "target_lang": "ru"
  }'
```

**English to Hebrew:**
```bash
curl -X POST "http://localhost:8000/api/v1/translate" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello world",
    "source_lang": "en",
    "target_lang": "he"
  }'
```

### Health Check

**Endpoint:** `GET /health`

Returns the health status of the service.

## Local Development

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Laurenichak/translator-service.git
   cd translator-service
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the service:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## Project Structure

```
translator-service/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── api/
│   │   └── routes.py        # API endpoints
│   └── services/
│       └── translator.py    # Translation service logic
├── Dockerfile               # Docker configuration
├── requirements.txt         # Python dependencies
├── .dockerignore           # Docker ignore file
├── .gitignore              # Git ignore file
└── README.md               # This file
```

## Technical Details

- **Framework:** FastAPI
- **ML Models:** HelsinkiNLP MarianMT models via HuggingFace Transformers
- **Python Version:** 3.11+
- **Container Base:** python:3.11-slim

## Notes

- Models are downloaded automatically on first run (may take a few minutes)
- The service loads all models at startup for optimal performance
- Language codes are case-insensitive (e.g., "HE" and "he" are equivalent)


