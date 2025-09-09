# Build and push the Docker image to GitHub Container Registry
# Replace YOUR_GITHUB_USERNAME with your GitHub username

# Login to GitHub Container Registry
# You need a Personal Access Token (PAT) with packages:read and packages:write scopes
# https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#authenticating-to-the-container-registry

# Run this command first and provide your GitHub username and PAT:
# docker login ghcr.io

# Build the image
docker build -t ghcr.io/YOUR_GITHUB_USERNAME/add:latest .

# Push the image
docker push ghcr.io/YOUR_GITHUB_USERNAME/add:latest
