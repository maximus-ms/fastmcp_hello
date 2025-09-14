# Use Python 3.11 slim image for optimal size and performance
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better Docker layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Make server.py executable
RUN chmod +x proxy.py

ENV FASTMCP_LOG_LEVEL=INFO

ENV DOCKER_CONTAINER=true

# For interactive mode, we need to handle signals properly
STOPSIGNAL SIGINT

# Run the FastMCP server
CMD ["python", "proxy.py"]
