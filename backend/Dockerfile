FROM python:3.12-slim

WORKDIR /app

# System deps
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

# Install Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Copy source
COPY . .

# Make src package importable
ENV PYTHONPATH=/app

EXPOSE 6100

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "6100"]
