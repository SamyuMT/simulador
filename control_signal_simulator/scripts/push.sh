#!/usr/bin/env bash
set -euo pipefail

# Usage: ./scripts/push.sh <dockerhub-username> <image-name> <tag>
DOCKERHUB_USER=${1:-sammt1}
IMAGE_NAME=${2:-control-signal-simulator}
TAG=${3:-latest}

IMAGE=${DOCKERHUB_USER}/${IMAGE_NAME}:${TAG}

echo "Building ${IMAGE}..."
docker build -t "${IMAGE}" .

echo "You will be prompted to login to Docker Hub if needed."
docker login

echo "Pushing ${IMAGE}..."
docker push "${IMAGE}"

echo "Done. Image pushed: ${IMAGE}"
