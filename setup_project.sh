#!/bin/bash

# SunSpot AI Portal - Complete Project Setup Script

set -e

echo "🚀 Setting up SunSpot AI Portal..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Create virtual environment
echo "📦 Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Setup directory structure
echo "📁 Creating directory structure..."
python scripts/setup_directories.py

# Initialize git (if not already)
if [ ! -d ".git" ]; then
    echo "📝 Initializing git repository..."
    git init
fi

# Create .env file from example
if [ ! -f ".env" ]; then
    echo "⚙️ Creating environment configuration..."
    cp .env.example .env
    echo "✅ Please update .env file with your configuration"
fi

# Setup frontend
echo "🌐 Setting up frontend..."
cd src/frontend

if command -v npm &> /dev/null; then
    echo "📦 Installing frontend dependencies..."
    npm install
    echo "🏗️ Building frontend..."
    npm run build
else
    echo "⚠️ npm not found. Frontend setup skipped. Please install Node.js to build the frontend."
fi

cd ../..

echo ""
echo "✅ Setup completed successfully!"
echo ""
echo "🎯 Next steps:"
echo "1. Update .env file with your configuration"
echo "2. Download datasets: python scripts/download_datasets.py --dataset SDO-HMI --start 2014-01-01 --end 2014-01-05 --out data/raw/SDO-HMI/"
echo "3. Preprocess data: python src/data/preprocess.py --dataset SDO-HMI --input data/raw/SDO-HMI/ --output data/processed/SDO-HMI/"
echo "4. Train models: python src/models/train_regression.py --arch resnet50 --epochs 10"
echo "5. Start backend: uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload"
echo "6. Start frontend: cd src/frontend && npm run dev"
echo ""
echo "🐳 Or use Docker: docker-compose up --build"
echo ""