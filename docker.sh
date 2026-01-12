#!/bin/bash

# Use WSL on Windows or Linux distro for the bash script

# Build the Docker image
docker build -t codebot .

# Run the Docker container with --network=host
docker run --network=host codebot
