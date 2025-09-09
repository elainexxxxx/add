#!/bin/bash

# Pull the latest image
docker pull ghcr.io/YOUR_GITHUB_USERNAME/add:latest

# Stop and remove the existing container if it exists
docker stop adk-agent || true
docker rm adk-agent || true

# Run the new container
docker run -d \
  --name adk-agent \
  -p 8000:8000 \
  -e MODEL_API_BASE="http://YOUR_MODEL_API_URL" \
  -e MODEL_NAME="YOUR_MODEL_NAME" \
  -e MODEL_API_KEY="YOUR_API_KEY" \
  ghcr.io/YOUR_GITHUB_USERNAME/add:latest

# Check if container is running
docker ps | grep adk-agent
