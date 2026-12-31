
# Use an official Python image
FROM python:3.12-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements into container
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .

# Expose Flask port
EXPOSE 5000

# Start Flask application
CMD ["python", "app.py"]
