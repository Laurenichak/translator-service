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
   docker build -t translator-service .
   ```

2. **Run the container:**
   ```bash
   docker run -p 8000:8000 translator-service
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

Returns the health status of the service, including:
- Service status (healthy/unhealthy)
- Number of loaded models
- Device information (CPU/GPU)

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": 2,
  "device": "cpu"
}
```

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

4. **Configure environment (optional):**
   ```bash
   cp .env.example .env
   # Edit .env file with your settings
   ```

5. **Run the service:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

6. **Run tests:**
   ```bash
   pytest
   ```

## Project Structure

```
translator-service/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration management
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py        # API endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   └── translator.py    # Translation service logic
│   └── utils/
│       ├── __init__.py
│       ├── exceptions.py    # Custom exceptions
│       └── logging_config.py # Logging configuration
├── tests/
│   ├── __init__.py
│   ├── test_api.py          # API endpoint tests
│   └── test_translator.py  # Translation service unit tests
├── Dockerfile               # Docker configuration
├── requirements.txt         # Python dependencies
├── pytest.ini              # Pytest configuration
├── .env.example            # Environment variables template
├── .dockerignore           # Docker ignore file
├── .gitignore              # Git ignore file
└── README.md               # This file
```

## Technical Details

- **Framework:** FastAPI
- **ML Models:** HelsinkiNLP MarianMT models via HuggingFace Transformers (using AutoTokenizer/AutoModelForSeq2SeqLM)
- **Python Version:** 3.11+
- **Container Base:** python:3.11-slim
- **Configuration:** Pydantic Settings (V2) with environment variables
- **Logging:** Structured logging with configurable levels and third-party library suppression
- **Testing:** pytest with API endpoint tests and unit tests

## Features

- ✅ **Production-ready** with proper error handling and logging
- ✅ **Input validation** with Pydantic models
- ✅ **Custom exceptions** for better error handling
- ✅ **Health check** with model status monitoring
- ✅ **Configuration management** via environment variables (Pydantic Settings V2)
- ✅ **Comprehensive tests** for API endpoints and translation service

## Notes

- Models are downloaded automatically on first run (may take a few minutes)
- The service loads all models at startup for optimal performance
- Language codes are case-insensitive (e.g., "HE" and "he" are equivalent)
- Text input is limited to 1000 characters maximum
- Configuration can be customized via `.env` file (see `.env.example`)
- The Docker image uses PyTorch CPU-only version for smaller image size and faster builds


