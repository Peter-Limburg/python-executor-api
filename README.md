#Python Script Executor API

A secure API service to execute Python scripts in a sandboxed environment

## Features

- Executes Python scripts safely with timeout protection
- Separates stdout from main() return value
- Built-in libraries available: os, pandas, numpy
- Input validation for main() function requirement
- JSON response format

## Local Development

```bash
# Build the Docker image
docker build -t python-executor .

# Run locally
docker run -p 8080:8080 python-executor
```

## Example Usage

```bash
curl -X POST https://python-executor-678682690137.us-central1.run.app/execute \
  -H "Content-Type: application/json" \
  -d '{"script": "def main():\n    return {\"test\": \"success\", \"value\": 42}"}'
```

## Cloud Run URL

**Live API:** https://python-executor-678682690137.us-central1.run.app

## API Response Format

```json
{
  "result": {...},  // Return value from main() function
  "stdout": "..."   // Print output from script execution
}
```

## Error Handling

```json
{
  "error": "Error message describing what went wrong"
}
```

## Security Implementation

Due to Cloud Run's kernel-level restrictions, I was unable to implement nsjail as required. The current implementation uses Python subprocess execution with:

- 10-second timeout limits
- Input validation requiring main() function presence
- Isolated temporary file execution in /tmp
- Proper stdout/stderr separation

**Production Considerations:** For enhanced security in production, this would be deployed on:

- AWS Lambda for better arbitrary code execution isolation
- Custom Kubernetes with relaxed security policies
- Dedicated sandboxing infrastructure with full nsjail compatibility

## Architecture

- **Flask API**: Handles HTTP requests and response formatting
- **Docker Container**: Provides isolated execution environment
- **Google Cloud Run**: Serverless deployment with automatic scaling
- **Built-in Libraries**: pandas, numpy, os available for user scripts

## Requirements

- Docker
- Google Cloud CLI (for deployment)
- Python 3.11+ with Flask, pandas, numpy

## Deployment

```bash
# Build and deploy to Google Cloud Run
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/python-executor
gcloud run deploy python-executor \
  --image gcr.io/YOUR_PROJECT_ID/python-executor \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --port 8080
```
