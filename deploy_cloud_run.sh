#!/bin/bash

# Configuration
SERVICE_NAME="gloria-promise-generator"
REGION="us-central1"

# Get current project ID
PROJECT_ID=$(gcloud config get-value project)

if [ -z "$PROJECT_ID" ]; then
  echo "Error: No Google Cloud Project ID found. Please set one using 'gcloud config set project [PROJECT_ID]'."
  exit 1
fi

echo "Deploying $SERVICE_NAME to Google Cloud Run..."
echo "Project ID: $PROJECT_ID"
echo "Region: $REGION"

# Enable necessary services (optional, but good practice)
# gcloud services enable cloudbuild.googleapis.com run.googleapis.com

# 1. Submit build to Cloud Build
echo "Building and pushing container image..."
gcloud builds submit --tag gcr.io/$PROJECT_ID/$SERVICE_NAME .

# 2. Deploy to Cloud Run
echo "Deploying to Cloud Run..."
gcloud run deploy $SERVICE_NAME \
  --image gcr.io/$PROJECT_ID/$SERVICE_NAME \
  --platform managed \
  --region $REGION \
  --allow-unauthenticated

echo "Deployment complete!"
