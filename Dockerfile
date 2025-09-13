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
RUN chmod +x server.py

# Expose port for HTTP mode (only if using HTTP mode)
EXPOSE 8000

# Set environment variables for STDIO mode (default)
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app
ENV FASTMCP_HTTP=false
ENV FASTMCP_LOG_LEVEL=WARNING

ENV DOCKER_CONTAINER=true

# Health check for HTTP mode
# HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    # CMD python -c "import requests; requests.get('http://localhost:8000/health', timeout=5)" || exit 1

# For interactive mode, we need to handle signals properly
STOPSIGNAL SIGINT

# Run the FastMCP server
CMD ["python", "server.py"]
