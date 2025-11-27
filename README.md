# YouTube Info API - AWS Chalice

YouTube video information API built with AWS Chalice and yt-dlp.

## Setup

1. Create and activate virtual environment:
```bash
uv venv
source .venv/bin/activate
```

2. Install dependencies:
```bash
uv pip install -r requirements.txt
```

3. Configure AWS credentials in `.env` or use AWS CLI:
```bash
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
```

4. Set your API token in `.chalice/config.json`:
```json
{
  "stages": {
    "dev": {
      "environment_variables": {
        "API_TOKEN": "your-secret-token-here"
      }
    }
  }
}
```

## Local Development

Run the local server:
```bash
source .venv/bin/activate
chalice local --port 8000
```

Test endpoints:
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

## Deployment to AWS

1. Deploy to dev stage:
```bash
source .venv/bin/activate
chalice deploy
```

2. The command will output your API endpoint URL:
```
https://xxxxxxxxxx.execute-api.us-east-1.amazonaws.com/api/
```

3. Test the deployed API:
```bash
curl https://your-api-id.execute-api.us-east-1.amazonaws.com/api/
```

## Update Existing Deployment

```bash
source .venv/bin/activate
chalice deploy
```

## View Logs

```bash
chalice logs
```

## Delete Deployment

```bash
chalice delete
```

## API Endpoints

- `GET /` - API information (no authentication required)
- `GET /info/{video_id}` - Fetch video info by YouTube video ID (requires Bearer token)
- `POST /info` - Fetch video info by URL (requires Bearer token)
  - Body: `{"url": "youtube_url"}`

## Authentication

The `/info` endpoints are protected by a simple token-based authorizer. Include your token in the `Authorization` header:

```
Authorization: Bearer your-secret-token-here
```

Set your token in `.chalice/config.json` under `environment_variables.API_TOKEN` before deployment.

## Configuration

Edit `.chalice/config.json` to modify:
- Lambda timeout (default: 300 seconds)
- Lambda memory (default: 512 MB)
- Environment variables
- Stage-specific settings
