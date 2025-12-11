# YouTube Info API - FastAPI

YouTube video information API built with FastAPI and yt-dlp.

## Setup

### Local Development

1. Create and activate virtual environment:
```bash
uv venv
source .venv/bin/activate
```

2. Install dependencies:
```bash
uv pip install -r requirements.txt
```

3. Set your API key as an environment variable:
```bash
export API_KEY=your-secret-token-here
```

4. Run the development server:
```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### Docker Setup

1. Build the Docker image:
```bash
docker build -t yt-dlp-api .
```

2. Run the container:
```bash
docker run -d -p 8000:8000 -e API_KEY=your-secret-token-here --name yt-dlp-api yt-dlp-api
```

3. View logs:
```bash
docker logs -f yt-dlp-api
```

4. Stop the container:
```bash
docker stop yt-dlp-api
docker rm yt-dlp-api
```

## API Documentation

FastAPI provides automatic interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Testing Endpoints

```bash
# Get API info (no auth required)
curl http://localhost:8000/

# Get video info by ID (requires auth)
curl -H "Authorization: Bearer your-secret-token-here" \
  http://localhost:8000/info/dQw4w9WgXcQ

# Get video info by URL (requires auth)
curl -X POST http://localhost:8000/info \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-secret-token-here" \
  -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

## API Endpoints

- `GET /` - API information (no authentication required)
- `GET /info/{video_id}` - Fetch video info by YouTube video ID (requires Bearer token)
- `POST /info` - Fetch video info by URL (requires Bearer token)
  - Body: `{"url": "youtube_url"}`

## Authentication

The `/info` endpoints are protected by API key authentication. Include your token in the `Authorization` header:

```
Authorization: Bearer your-secret-token-here
```

The API key can be set via the `API_KEY` environment variable.

## Deployment

### Using Docker Compose

Create a `docker-compose.yml`:

```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - API_KEY=your-secret-token-here
    restart: unless-stopped
```

Run with:
```bash
docker-compose up -d
```

### Production Deployment

For production deployment, consider:

1. **Using a production ASGI server** (Uvicorn with Gunicorn):
```bash
pip install gunicorn
gunicorn app:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

2. **Deploying to cloud platforms**:
   - AWS ECS/Fargate with the Docker container
   - Google Cloud Run
   - Azure Container Instances
   - Kubernetes cluster

3. **Adding a reverse proxy** (Nginx, Traefik, etc.) for SSL/TLS termination
