# Google ADK Agent

This repository contains a Google Agent Development Kit (ADK) agent that provides addition functionality.

## Local Development

To run the agent locally:

1. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the agent:
   ```
   adk serve app --enable_web_interface
   ```

3. Access the web interface at http://localhost:8000

## Environment Variables

You can configure the agent using the following environment variables:

- `MODEL_API_BASE`: The base URL of your LLM API (default: http://10.96.184.114:8001/vllm/v1)
- `MODEL_NAME`: The name of the model to use (default: hosted_vllm/hosted_vllm/Qwen3-235B-A22B-GPTQ-Int4)
- `MODEL_API_KEY`: The API key for the model (default: abc123)

## Docker

### Build locally
```
docker build -t adk-add-agent .
```

### Run locally
```
docker run -p 8000:8000 adk-add-agent
```

### Pull from GitHub Container Registry
```
docker pull ghcr.io/YOUR_GITHUB_USERNAME/add:latest
docker run -p 8000:8000 ghcr.io/YOUR_GITHUB_USERNAME/add:latest
```

## Deploying to Linux Server

To deploy this agent to a Linux server:

1. Ensure Docker is installed on your Linux server.
2. Pull the image from GitHub Container Registry:
   ```
   docker pull ghcr.io/YOUR_GITHUB_USERNAME/add:latest
   ```
3. Run the container:
   ```
   docker run -d -p 8000:8000 --name adk-agent ghcr.io/YOUR_GITHUB_USERNAME/add:latest
   ```
4. Access the web interface at http://YOUR_SERVER_IP:8000
