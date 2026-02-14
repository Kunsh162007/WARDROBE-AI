FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for Docker layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Create uploads directory
RUN mkdir -p /app/backend/uploads

# Expose ports
EXPOSE 8000 8501

# Start script runs both services
COPY start.sh .
RUN chmod +x start.sh

CMD ["./start.sh"]
