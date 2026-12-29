# Download the base image
FROM python:3.12-slim

# Create working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Update system and clean cache
RUN apt-get update -y && \
    rm -rf /var/lib/apt/lists/*

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app ./app 
