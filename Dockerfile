# Stage 1: Build Frontend
FROM node:22-alpine AS frontend-build
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

# Stage 2: Build Backend & Serve
FROM python:3.11-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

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

