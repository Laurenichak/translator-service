# Production Ready Guidelines & Best Practices

## Table of Contents
1. [Python Best Practices](#python-best-practices)
2. [Production Ready Checklist](#production-ready-checklist)
3. [Security Guidelines](#security-guidelines)
4. [Performance Optimization](#performance-optimization)
5. [Testing Best Practices](#testing-best-practices)
6. [Documentation Standards](#documentation-standards)
7. [Deployment & DevOps](#deployment--devops)
8. [Monitoring & Logging](#monitoring--logging)
9. [Error Handling & Resilience](#error-handling--resilience)
10. [Project-Specific Guidelines](#project-specific-guidelines)

---

## Python Best Practices

### 1. Code Style & Formatting

#### PEP 8 Compliance
- Follow PEP 8 as the primary code style guide
- Maximum line length: 88-100 characters (recommended to use Black formatter)
- Variable names: `snake_case` for variables and functions, `PascalCase` for classes
- Constant names: `UPPER_SNAKE_CASE`

#### Type Hints
```python
# ✅ Good - with type hints
def translate(
    text: str, 
    source_lang: str, 
    target_lang: str
) -> str:
    """Translate text from source to target language."""
    pass

# ❌ Bad - without type hints
def translate(text, source_lang, target_lang):
    pass
```

#### Docstrings
```python
# ✅ Good - detailed docstring
def translate(self, text: str, source_lang: str, target_lang: str) -> str:
    """
    Translate text from source language to target language.
    
    Args:
        text: The text to translate
        source_lang: Source language code (ISO 639-1, e.g., 'he', 'en')
        target_lang: Target language code (ISO 639-1, e.g., 'ru', 'he')
        
    Returns:
        The translated text as a string
        
    Raises:
        ValueError: If the language pair is not supported
        TranslationError: If translation fails
        
    Example:
        >>> service = TranslationService()
        >>> service.translate("שלום", "he", "ru")
        "Привет"
    """
    pass
```

### 2. Project Structure

```
translator-service/
├── app/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── config.py            # Configuration management
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py        # API endpoints
│   │   └── dependencies.py  # Shared dependencies
│   ├── services/
│   │   ├── __init__.py
│   │   └── translator.py    # Business logic
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py       # Pydantic models
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logging.py       # Logging configuration
│   │   └── exceptions.py    # Custom exceptions
│   └── tests/
│       ├── __init__.py
│       ├── test_api/
│       ├── test_services/
│       └── conftest.py      # pytest fixtures
├── .env.example             # Environment variables template
├── .gitignore
├── .dockerignore
├── Dockerfile
├── docker-compose.yml       # For local development
├── requirements.txt
├── requirements-dev.txt     # Development dependencies
├── pytest.ini              # pytest configuration
├── pyproject.toml          # Project metadata & tool configs
├── README.md
└── PRODUCTION_GUIDELINES.md # This file
```

### 3. Dependency Management

#### requirements.txt Structure
```txt
# Core dependencies
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
transformers==4.35.0
torch==2.1.0
sentencepiece==0.1.99

# Production dependencies
python-multipart==0.0.6
python-jose[cryptography]==3.3.0  # For JWT if needed
passlib[bcrypt]==1.7.4            # For password hashing if needed
redis==5.0.1                       # For caching
prometheus-client==0.19.0          # For metrics
```

#### requirements-dev.txt
```txt
# Testing
pytest==7.4.3
pytest-asyncio==0.21.1
pytest-cov==4.1.0
httpx==0.25.2  # For testing FastAPI

# Code Quality
black==23.11.0
flake8==6.1.0
mypy==1.7.1
isort==5.12.0
pylint==3.0.3

# Development
ipython==8.18.1
```

#### Version Pinning
- ✅ **Production**: Pin exact versions (`==`)
- ✅ **Development**: Can use `>=` with upper bound
- ✅ **Security**: Update dependencies regularly

### 4. Environment Variables

#### .env.example
```env
# Application
APP_NAME=translation-service
APP_VERSION=1.0.0
ENVIRONMENT=production
DEBUG=false

# Server
HOST=0.0.0.0
PORT=8000
WORKERS=4

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=json

# Model Configuration
MODEL_CACHE_DIR=/app/models
MAX_TEXT_LENGTH=512
BATCH_SIZE=32

# Performance
ENABLE_CACHING=true
CACHE_TTL=3600
REDIS_URL=redis://localhost:6379/0

# Security
ALLOWED_ORIGINS=https://example.com
API_KEY_REQUIRED=false
RATE_LIMIT_PER_MINUTE=60

# Monitoring
ENABLE_METRICS=true
METRICS_PORT=9090
```

#### Using Environment Variables
```python
# app/config.py
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    app_name: str = "translation-service"
    environment: str = "production"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000
    log_level: str = "INFO"
    max_text_length: int = 512
    enable_caching: bool = True
    redis_url: Optional[str] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
```

---

## Production Ready Checklist

### ✅ Core Requirements

- [x] **Error Handling**: Error handling at all levels
- [x] **Input Validation**: Validation of all inputs
- [x] **Logging**: Structured and detailed logs
- [x] **Documentation**: Automatic API documentation (Swagger/OpenAPI)
- [x] **Health Checks**: Health check endpoints
- [x] **Docker**: Full containerization
- [x] **Environment Configuration**: Use of environment variables

### ⚠️ Recommended Additions

- [ ] **Rate Limiting**: Request rate limiting
- [ ] **Caching**: Cache for common translations
- [ ] **Metrics**: Performance monitoring (Prometheus)
- [ ] **Security Headers**: Security headers in HTTP responses
- [ ] **Graceful Shutdown**: Graceful shutdown
- [ ] **Connection Pooling**: Pool management for resources
- [ ] **Retry Logic**: Retry for critical operations
- [ ] **Circuit Breaker**: Circuit breaker pattern
- [ ] **Unit Tests**: Test coverage >80%
- [ ] **Integration Tests**: Integration tests
- [ ] **Load Testing**: Load testing
- [ ] **CI/CD Pipeline**: Build and deploy automation

---

## Security Guidelines

### 1. Input Validation

```python
# ✅ Good - detailed validation
from pydantic import BaseModel, Field, validator

class TranslationRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)
    source_lang: str = Field(..., pattern="^[a-z]{2}$")
    target_lang: str = Field(..., pattern="^[a-z]{2}$")
    
    @validator('text')
    def validate_text(cls, v):
        if not v.strip():
            raise ValueError('Text cannot be empty or whitespace only')
        return v.strip()
    
    @validator('source_lang', 'target_lang')
    def validate_language_codes(cls, v):
        allowed = {'he', 'ru', 'en'}
        if v.lower() not in allowed:
            raise ValueError(f'Language code must be one of: {allowed}')
        return v.lower()
```

### 2. Rate Limiting

```python
# Using slowapi
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@router.post("/translate")
@limiter.limit("10/minute")  # 10 requests per minute
async def translate(request: Request, body: TranslationRequest):
    pass
```

### 3. Security Headers

```python
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.cors import CORSMiddleware

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins.split(","),
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
    max_age=3600,
)

# Security Headers Middleware
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response
```

### 4. Secrets Management

```python
# ❌ Bad - hardcoded secrets
API_KEY = "secret123"

# ✅ Good - environment variables
import os
from typing import Optional

API_KEY: Optional[str] = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("API_KEY environment variable is required")
```

### 5. SQL Injection Prevention
- If using a database, always use parameterized queries
- FastAPI with SQLAlchemy does this automatically

---

## Performance Optimization

### 1. Async/Await

```python
# ✅ Good - async endpoints
@router.post("/translate")
async def translate(request: TranslationRequest):
    # I/O operations should be async
    result = await translation_service.translate_async(...)
    return result

# ⚠️ Note - PyTorch operations are synchronous
# but can be wrapped in executor
import asyncio
from concurrent.futures import ThreadPoolExecutor

executor = ThreadPoolExecutor(max_workers=4)

async def translate_async(self, text: str, ...):
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(
        executor, 
        self.translate_sync, 
        text, ...
    )
    return result
```

### 2. Caching

```python
# Using Redis for caching
import redis
import json
import hashlib

redis_client = redis.from_url(settings.redis_url)

def get_cache_key(text: str, source_lang: str, target_lang: str) -> str:
    """Generate cache key from translation parameters."""
    key_string = f"{text}:{source_lang}:{target_lang}"
    return hashlib.md5(key_string.encode()).hexdigest()

async def translate_with_cache(text: str, source_lang: str, target_lang: str):
    cache_key = get_cache_key(text, source_lang, target_lang)
    
    # Check cache
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)
    
    # Translate
    result = await translation_service.translate(text, source_lang, target_lang)
    
    # Cache result
    redis_client.setex(
        cache_key, 
        settings.cache_ttl, 
        json.dumps(result)
    )
    
    return result
```

### 3. Model Loading Optimization

```python
# ✅ Good - lazy loading with singleton
from functools import lru_cache

class TranslationService:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    @lru_cache(maxsize=2)
    def _get_model(self, source_lang: str, target_lang: str):
        """Cache loaded models."""
        model_key = (source_lang, target_lang)
        if model_key not in self.models:
            self._load_model(source_lang, target_lang)
        return self.models[model_key]
```

### 4. Batch Processing

```python
def translate_batch(
    self, 
    texts: List[str], 
    source_lang: str, 
    target_lang: str
) -> List[str]:
    """Translate multiple texts efficiently."""
    model = self.models[(source_lang, target_lang)]
    tokenizer = self.tokenizers[(source_lang, target_lang)]
    
    # Batch tokenization
    inputs = tokenizer(
        texts, 
        return_tensors="pt", 
        padding=True, 
        truncation=True,
        max_length=512
    )
    inputs = {k: v.to(self.device) for k, v in inputs.items()}
    
    # Batch translation
    with torch.no_grad():
        translated = model.generate(**inputs)
    
    # Decode batch
    results = [
        tokenizer.decode(t, skip_special_tokens=True) 
        for t in translated
    ]
    
    return results
```

### 5. Resource Management

```python
# ✅ Good - context managers
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Loading translation models...")
    translation_service.load_models()
    logger.info("Service ready")
    yield
    # Shutdown
    logger.info("Shutting down...")
    translation_service.cleanup()
    logger.info("Shutdown complete")

app = FastAPI(lifespan=lifespan)
```

---

## Testing Best Practices

### 1. Test Structure

```python
# tests/test_api/test_routes.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_translate_hebrew_to_russian():
    """Test Hebrew to Russian translation."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "שלום",
            "source_lang": "he",
            "target_lang": "ru"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "translated_text" in data
    assert data["source_lang"] == "he"
    assert data["target_lang"] == "ru"

def test_translate_invalid_language_pair():
    """Test translation with unsupported language pair."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello",
            "source_lang": "en",
            "target_lang": "fr"  # Not supported
        }
    )
    assert response.status_code == 400
    assert "not supported" in response.json()["detail"].lower()

def test_translate_empty_text():
    """Test translation with empty text."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "",
            "source_lang": "he",
            "target_lang": "ru"
        }
    )
    assert response.status_code == 422  # Validation error
```

### 2. Unit Tests

```python
# tests/test_services/test_translator.py
import pytest
from app.services.translator import TranslationService

@pytest.fixture
def translation_service():
    return TranslationService()

def test_translate_hebrew_to_russian(translation_service):
    result = translation_service.translate("שלום", "he", "ru")
    assert isinstance(result, str)
    assert len(result) > 0

def test_translate_unsupported_pair(translation_service):
    with pytest.raises(ValueError, match="not supported"):
        translation_service.translate("Hello", "en", "fr")
```

### 3. Integration Tests

```python
# tests/integration/test_api_integration.py
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_full_translation_flow():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post(
            "/api/v1/translate",
            json={
                "text": "שלום עולם",
                "source_lang": "he",
                "target_lang": "ru"
            }
        )
        assert response.status_code == 200
        assert response.json()["translated_text"]
```

### 4. Test Configuration

```ini
# pytest.ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    -v
    --strict-markers
    --cov=app
    --cov-report=html
    --cov-report=term-missing
    --cov-fail-under=80
markers =
    unit: Unit tests
    integration: Integration tests
    slow: Slow running tests
```

### 5. Test Coverage Goals

- **Unit Tests**: >80% coverage
- **Integration Tests**: All endpoints
- **E2E Tests**: Critical scenarios

---

## Documentation Standards

### 1. Code Documentation

```python
class TranslationService:
    """
    Service for translating text using HelsinkiNLP MarianMT models.
    
    This service provides translation capabilities for the following language pairs:
    - Hebrew to Russian (he-ru)
    - English to Hebrew (en-he)
    
    The service uses pre-trained models from HuggingFace Transformers library
    and loads them into memory at initialization for optimal performance.
    
    Attributes:
        models: Dictionary mapping language pairs to loaded models
        tokenizers: Dictionary mapping language pairs to tokenizers
        device: Computing device (cuda or cpu)
    
    Example:
        >>> service = TranslationService()
        >>> result = service.translate("שלום", "he", "ru")
        >>> print(result)
        "Привет"
    """
```

### 2. API Documentation

```python
@router.post(
    "/translate",
    response_model=TranslationResponse,
    status_code=200,
    summary="Translate text",
    description="""
    Translate text from source language to target language.
    
    **Supported Language Pairs:**
    - Hebrew → Russian (he-ru)
    - English → Hebrew (en-he)
    
    **Limitations:**
    - Maximum text length: 5000 characters
    - Rate limit: 60 requests per minute
    
    **Example:**
    ```json
    {
        "text": "שלום עולם",
        "source_lang": "he",
        "target_lang": "ru"
    }
    ```
    """,
    responses={
        200: {
            "description": "Translation successful",
            "content": {
                "application/json": {
                    "example": {
                        "translated_text": "Привет мир",
                        "source_lang": "he",
                        "target_lang": "ru"
                    }
                }
            }
        },
        400: {"description": "Invalid language pair"},
        422: {"description": "Validation error"},
        500: {"description": "Internal server error"},
        429: {"description": "Rate limit exceeded"}
    }
)
async def translate(request: TranslationRequest):
    pass
```

### 3. README.md Structure

```markdown
# Translation Service

## Overview
Brief description of the service

## Features
- List of features

## Quick Start
- Installation instructions
- Running instructions

## API Documentation
- Endpoint descriptions
- Example requests

## Development
- Setup instructions
- Testing
- Contributing

## Deployment
- Docker instructions
- Environment variables
- Production considerations

## Architecture
- System design
- Components

## Troubleshooting
- Common issues
- Solutions
```

---

## Deployment & DevOps

### 1. Docker Best Practices

```dockerfile
# ✅ Good - Multi-stage build
FROM python:3.11-slim as builder

WORKDIR /app

# Install build dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Final stage
FROM python:3.11-slim

WORKDIR /app

# Copy only necessary files
COPY --from=builder /root/.local /root/.local
COPY app/ ./app/

# Make sure scripts in .local are usable
ENV PATH=/root/.local/bin:$PATH

# Create non-root user
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')"

EXPOSE 8000

# Use exec form for CMD
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 2. Docker Compose for Development

```yaml
# docker-compose.yml
version: '3.8'

services:
  translation-service:
    build: .
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=development
      - LOG_LEVEL=DEBUG
      - REDIS_URL=redis://redis:6379/0
    volumes:
      - ./app:/app/app
      - model-cache:/app/models
    depends_on:
      - redis
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis-data:/data
    restart: unless-stopped

volumes:
  model-cache:
  redis-data:
```

### 3. CI/CD Pipeline (GitHub Actions)

```yaml
# .github/workflows/ci.yml
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install -r requirements-dev.txt
    
    - name: Lint with flake8
      run: |
        flake8 app --count --select=E9,F63,F7,F82 --show-source --statistics
        flake8 app --count --exit-zero --max-complexity=10 --max-line-length=88 --statistics
    
    - name: Format check with black
      run: black --check app
    
    - name: Type check with mypy
      run: mypy app
    
    - name: Test with pytest
      run: |
        pytest --cov=app --cov-report=xml --cov-report=html
    
    - name: Upload coverage
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml

  build:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Build Docker image
      run: docker build -t translation-service:${{ github.sha }} .
    
    - name: Push to registry
      run: |
        echo "${{ secrets.DOCKER_PASSWORD }}" | docker login -u "${{ secrets.DOCKER_USERNAME }}" --password-stdin
        docker tag translation-service:${{ github.sha }} translation-service:latest
        docker push translation-service:${{ github.sha }}
        docker push translation-service:latest
```

### 4. Kubernetes Deployment (Optional)

```yaml
# k8s/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: translation-service
spec:
  replicas: 3
  selector:
    matchLabels:
      app: translation-service
  template:
    metadata:
      labels:
        app: translation-service
    spec:
      containers:
      - name: translation-service
        image: translation-service:latest
        ports:
        - containerPort: 8000
        env:
        - name: ENVIRONMENT
          value: "production"
        - name: REDIS_URL
          valueFrom:
            configMapKeyRef:
              name: translation-config
              key: redis-url
        resources:
          requests:
            memory: "2Gi"
            cpu: "1000m"
          limits:
            memory: "4Gi"
            cpu: "2000m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 60
          periodSeconds: 30
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
---
apiVersion: v1
kind: Service
metadata:
  name: translation-service
spec:
  selector:
    app: translation-service
  ports:
  - port: 80
    targetPort: 8000
  type: LoadBalancer
```

---

## Monitoring & Logging

### 1. Structured Logging

```python
# app/utils/logging.py
import logging
import sys
from pythonjsonlogger import jsonlogger

def setup_logging(log_level: str = "INFO", log_format: str = "json"):
    """Configure application logging."""
    
    if log_format == "json":
        handler = logging.StreamHandler(sys.stdout)
        formatter = jsonlogger.JsonFormatter(
            '%(asctime)s %(name)s %(levelname)s %(message)s'
        )
        handler.setFormatter(formatter)
    else:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
    
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    root_logger.addHandler(handler)
    
    return root_logger

# Usage
logger = logging.getLogger(__name__)

logger.info("Translation request", extra={
    "source_lang": "he",
    "target_lang": "ru",
    "text_length": len(text),
    "user_id": user_id
})
```

### 2. Metrics Collection

```python
# app/utils/metrics.py
from prometheus_client import Counter, Histogram, Gauge
from fastapi import Request
import time

# Metrics
translation_requests = Counter(
    'translation_requests_total',
    'Total number of translation requests',
    ['source_lang', 'target_lang', 'status']
)

translation_duration = Histogram(
    'translation_duration_seconds',
    'Time spent translating',
    ['source_lang', 'target_lang']
)

active_models = Gauge(
    'active_models',
    'Number of loaded models'
)

# Middleware
@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    
    if request.url.path == "/api/v1/translate":
        source_lang = request.state.source_lang
        target_lang = request.state.target_lang
        status = "success" if response.status_code == 200 else "error"
        
        translation_requests.labels(
            source_lang=source_lang,
            target_lang=target_lang,
            status=status
        ).inc()
        
        translation_duration.labels(
            source_lang=source_lang,
            target_lang=target_lang
        ).observe(duration)
    
    return response
```

### 3. Health Check Enhancement

```python
@app.get("/health")
async def health():
    """Enhanced health check endpoint."""
    health_status = {
        "status": "healthy",
        "version": settings.app_version,
        "environment": settings.environment,
        "checks": {
            "models": check_models_loaded(),
            "redis": await check_redis_connection(),
            "memory": check_memory_usage()
        }
    }
    
    # If any check fails, return 503
    if not all(health_status["checks"].values()):
        health_status["status"] = "unhealthy"
        return JSONResponse(
            status_code=503,
            content=health_status
        )
    
    return health_status

def check_models_loaded() -> bool:
    """Check if all required models are loaded."""
    return len(translation_service.models) == len(translation_service.MODEL_MAP)
```

---

## Error Handling & Resilience

### 1. Custom Exceptions

```python
# app/utils/exceptions.py
class TranslationError(Exception):
    """Base exception for translation errors."""
    pass

class ModelNotLoadedError(TranslationError):
    """Raised when a model is not loaded."""
    pass

class TranslationTimeoutError(TranslationError):
    """Raised when translation times out."""
    pass

class InvalidLanguagePairError(TranslationError):
    """Raised when language pair is invalid."""
    pass
```

### 2. Error Handling Middleware

```python
# app/main.py
from fastapi.responses import JSONResponse
from app.utils.exceptions import TranslationError

@app.exception_handler(TranslationError)
async def translation_error_handler(request: Request, exc: TranslationError):
    """Handle translation-specific errors."""
    logger.error(f"Translation error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Translation failed",
            "message": str(exc),
            "type": exc.__class__.__name__
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle all other exceptions."""
    logger.error(f"Unhandled exception: {exc}", exc_info=True, extra={
        "path": request.url.path,
        "method": request.method
    })
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": "An unexpected error occurred"
        }
    )
```

### 3. Retry Logic

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10)
)
async def translate_with_retry(text: str, source_lang: str, target_lang: str):
    """Translate with automatic retry on failure."""
    try:
        return await translation_service.translate(text, source_lang, target_lang)
    except Exception as e:
        logger.warning(f"Translation failed, retrying: {e}")
        raise
```

### 4. Timeout Handling

```python
import asyncio
from asyncio import TimeoutError

async def translate_with_timeout(
    text: str, 
    source_lang: str, 
    target_lang: str,
    timeout: int = 30
):
    """Translate with timeout."""
    try:
        return await asyncio.wait_for(
            translation_service.translate(text, source_lang, target_lang),
            timeout=timeout
        )
    except TimeoutError:
        logger.error(f"Translation timeout after {timeout}s")
        raise TranslationTimeoutError(f"Translation exceeded {timeout}s timeout")
```

---

## Project-Specific Guidelines

### 1. Translation Service Requirements

#### Supported Language Pairs
- ✅ Hebrew → Russian (he-ru)
- ✅ English → Hebrew (en-he)

#### Model Management
- Models should be loaded at startup for optimal performance
- Use lazy loading for additional models if needed
- Implement model caching to avoid reloading

#### Text Limitations
- Maximum text length: 5000 characters (configurable)
- Truncation for longer texts with warning
- Batch processing support for multiple texts

### 2. API Design

#### RESTful Principles
- Use proper HTTP methods (GET, POST)
- Consistent URL structure (`/api/v1/...`)
- Proper status codes (200, 400, 422, 500, 429)
- Versioning in URL path

#### Request/Response Format
```json
// Request
{
    "text": "שלום עולם",
    "source_lang": "he",
    "target_lang": "ru"
}

// Response
{
    "translated_text": "Привет мир",
    "source_lang": "he",
    "target_lang": "ru",
    "confidence": 0.95  // Optional
}
```

### 3. Performance Considerations

#### Model Loading
- Load models at application startup
- Use GPU if available (CUDA)
- Keep models in memory for fast access

#### Translation Optimization
- Batch processing for multiple texts
- Caching frequently translated texts
- Async processing for concurrent requests

#### Resource Management
- Monitor memory usage (models are large)
- Implement connection pooling
- Graceful degradation under load

### 4. Testing Requirements

#### Must Have Tests
- [ ] Unit tests for translation service
- [ ] API endpoint tests
- [ ] Error handling tests
- [ ] Input validation tests
- [ ] Language pair validation tests

#### Nice to Have Tests
- [ ] Load testing
- [ ] Stress testing
- [ ] Integration tests with real models
- [ ] Performance benchmarks

### 5. Deployment Checklist

#### Pre-Deployment
- [ ] All tests passing
- [ ] Code review completed
- [ ] Documentation updated
- [ ] Environment variables configured
- [ ] Docker image built and tested
- [ ] Health checks verified

#### Production Deployment
- [ ] Deploy to staging first
- [ ] Smoke tests on staging
- [ ] Monitor metrics
- [ ] Gradual rollout (if applicable)
- [ ] Rollback plan ready

#### Post-Deployment
- [ ] Monitor logs
- [ ] Check metrics
- [ ] Verify health endpoints
- [ ] Test translation endpoints
- [ ] Monitor resource usage

---

## Additional Resources

### Python Best Practices
- [PEP 8 Style Guide](https://pep8.org/)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)
- [FastAPI Best Practices](https://fastapi.tiangolo.com/tutorial/)

### Security
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Python Security Best Practices](https://python.readthedocs.io/en/latest/library/security.html)

### Testing
- [pytest Documentation](https://docs.pytest.org/)
- [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/)

### Docker
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Multi-stage Builds](https://docs.docker.com/build/building/multi-stage/)

### Monitoring
- [Prometheus Best Practices](https://prometheus.io/docs/practices/)
- [Structured Logging](https://www.structlog.org/)

---

## Summary

A production-ready project must meet all the following criteria:

1. **Quality Code**: PEP 8, type hints, docstrings, clean code
2. **Security**: Input validation, rate limiting, security headers
3. **Performance**: Async, caching, optimization
4. **Reliability**: Error handling, retry logic, graceful shutdown
5. **Monitoring**: Logging, metrics, health checks
6. **Testing**: Unit tests, integration tests, coverage >80%
7. **Documentation**: API docs, README, code comments
8. **Deployment**: Docker, CI/CD, environment configuration

The current project includes the foundation, and can be improved by adding the components mentioned in this document.

---

**Last Updated**: 2024
**Version**: 1.0.0
