# SunSpot AI Portal

A complete full-stack application for sunspot magnetic field analysis using deep learning and ensemble methods.

## Quick Start

```bash
# Clone and setup
git clone <repository>
cd sunspot-ai-portal
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download sample data
python scripts/download_datasets.py --dataset SDO-HMI --start 2014-01-01 --end 2014-01-05 --out data/raw/SDO-HMI/
python scripts/download_datasets.py --dataset SOHO-MDI --start 2003-01-01 --end 2003-01-05 --out data/raw/SOHO-MDI/

# Preprocess data
python src/data/preprocess.py --dataset SDO-HMI --input data/raw/SDO-HMI/ --output data/processed/SDO-HMI/
python src/data/preprocess.py --dataset SOHO-MDI --input data/raw/SOHO-MDI/ --output data/processed/SOHO-MDI/

# Train models
python src/models/train_regression.py --arch resnet50 --epochs 10 --batch-size 16
python src/models/train_classification.py --arch efficientnetb0 --epochs 10 --batch-size 16

# Extract features and train ensemble
python src/models/extract_features.py --model-type regression
python src/models/train_tabular.py --task regression

# Run tests
pytest tests/ -v

# Start backend
uvicorn src.app.main:app --host 0.0.0.0 --port 8000

# In another terminal, start frontend
cd src/frontend
npm install
npm run dev