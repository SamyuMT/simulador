FROM python:3.11-slim

# Create app directory
WORKDIR /app

# Install system deps for matplotlib/scipy
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gfortran \
    libopenblas-dev \
    libfreetype6-dev \
    libpng-dev \
    pkg-config \
 && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt ./
RUN python -m pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . /app

# Expose default port
EXPOSE 5000

# Use a simple production server; allow overriding PORT env var at runtime
ENV PORT=5000
# Use shell form so the PORT environment variable is expanded at container start
CMD gunicorn --bind 0.0.0.0:$PORT app:app -w 1
