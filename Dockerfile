# Stage 1: Build Frontend
FROM node:18-alpine as frontend-build
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# Stage 2: Build Backend & Serve
FROM python:3.11-slim
WORKDIR /app

# Install system dependencies for PyMuPDF if needed (often wheels are enough)
# RUN apt-get update && apt-get install -y ...

COPY requirements.txt .
# If requirements.txt doesn't exist, we can install directly or generate it.
# We'll assume requirements.txt is generated or we install specific packages
RUN pip install fastapi uvicorn sqlalchemy python-docx pymupdf python-multipart

# Copy backend code
COPY backend ./backend

# Copy the pre-seeded database to the backend directory
COPY backend/sql_app.db ./backend/sql_app.db

# Copy built frontend assets
COPY --from=frontend-build /app/frontend/dist ./static

# Expose port
EXPOSE 8080

# Run command
# Cloud Run expects listening on PORT env var (default 8080)
CMD ["sh", "-c", "uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8080}"]
