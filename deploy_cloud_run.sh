#!/bin/bash
set -euo pipefail

# Configuration
SERVICE_NAME="gloria-promises"
REGION="us-central1"
SECRET_NAME="gloria-promises-admin-password"
ADMIN_USERNAME="admin"

# Get current project ID
PROJECT_ID=$(gcloud config get-value project --quiet)

if [ -z "${PROJECT_ID}" ]; then
  echo "Error: No Google Cloud Project ID found. Please set one using 'gcloud config set project [PROJECT_ID]'."
  exit 1
fi

echo "Deploying ${SERVICE_NAME} to Google Cloud Run..."
echo "Project ID: ${PROJECT_ID}"
echo "Region: ${REGION}"

CLOUDSDK_CORE_INTERACTIVE_UX_STYLE=OFF gcloud run deploy "${SERVICE_NAME}" \
  --project="${PROJECT_ID}" \
  --source . \
  --region="${REGION}" \
  --allow-unauthenticated \
  --set-env-vars="ADMIN_USERNAME=${ADMIN_USERNAME}" \
  --set-secrets="ADMIN_PASSWORD=${SECRET_NAME}:latest" \
  --labels=managed-by=antigravity \
  --quiet

echo "Deployment complete!"

