#!/bin/bash

# SunSpot AI Portal - Frontend Serve Script
# This script builds and serves the frontend application

cd src/frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies..."
    npm install
fi

# Build for production
echo "Building frontend for production..."
npm run build

# Serve using Python HTTP server (or you can use nginx in production)
echo "Starting frontend server on http://localhost:3000"
cd dist

# Check if Python 3 is available
if command -v python3 &> /dev/null; then
    python3 -m http.server 3000
elif command -v python &> /dev/null; then
    python -m http.server 3000
else
    echo "Python is required to serve the frontend. Please install Python or use a different HTTP server."
    exit 1
fi