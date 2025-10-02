# Use an official Python runtime as a parent image
FROM python:3.12-slim as builder

# Set the working directory in the container
WORKDIR /app

# Install poetry
RUN pip install poetry

# Copy the project files into the container
COPY pyproject.toml poetry.lock ./

# Install dependencies
RUN poetry install --no-dev

# Copy the rest of the application's source code from the host to the image's filesystem
COPY . .

# Use a non-root user
RUN useradd --create-home appuser
WORKDIR /home/appuser/app
USER appuser

# Command to run the application
CMD ["poetry", "run", "python", "main.py"]
