# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set the working directory in the container
WORKDIR /app

# Install netcat, which is needed by the command in docker-compose.yml
RUN apt-get update && apt-get install -y netcat-openbsd

# --- FINAL, ROBUST FIX ---
# Install all required Python packages in a single command to ensure everything is available.
# This bypasses any issues with the requirements.txt file.
RUN pip install \
    django \
    djangorestframework \
    django-cors-headers \
    python-dotenv \
    mysql-connector-python \
    requests \
    beautifulsoup4 \
    yt-dlp \
    google-generativeai

# Copy the rest of the application's code
COPY . /app/