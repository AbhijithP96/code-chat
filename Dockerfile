# Use official Python 3.11 base image
FROM python:3.12

# Set working directory inside the container
WORKDIR /app

# Upgrade pip to the latest version
RUN pip install --upgrade pip

# Copy source code, saved model, and inference scripts into the container
COPY . /app

# Install required dependencies for inference and API serving
RUN pip install -r /app/requirements.txt

# Set enviroment variable to get ollama working
ENV OLLAMA_BASE_URL=http://host.docker.internal:11434

# Start the Streamlit application
CMD ["streamlit", "run", "app.py"]