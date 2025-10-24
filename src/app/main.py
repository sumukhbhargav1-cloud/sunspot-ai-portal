#!/usr/bin/env python3
"""
SunSpot AI Portal Backend - Fixed version with path handling
"""

import sys
import os

# Fix Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
import uvicorn
import sqlite3
from datetime import datetime
import uuid
import numpy as np
import cv2
from PIL import Image
import torch
import torchvision.transforms as transforms
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="SunSpot AI Portal", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Simple inference engine for demo
class DemoInferenceEngine:
    def __init__(self):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        logger.info(f"Using device: {self.device}")

    def preprocess_image(self, image_data):
        """Preprocess uploaded image for inference"""
        try:
            # Convert bytes to numpy array
            nparr = np.frombuffer(image_data, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if image is None:
                raise ValueError("Could not decode image")

            # Convert to PIL Image and apply transforms
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(image_rgb)

            transform = transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize(
                    mean=[0.485, 0.456, 0.406],
                    std=[0.229, 0.224, 0.225]
                )
            ])

            return transform(pil_image).unsqueeze(0).to(self.device)
        except Exception as e:
            logger.error(f"Image preprocessing error: {e}")
            raise

    def run_regression(self, image_tensor):
        """Run regression inference - demo version"""
        # For demo, return realistic values based on random noise
        torch.manual_seed(hash(str(datetime.now())) % 10000)
        base_value = 250.0  # Average magnetic field strength
        variation = torch.randn(1).item() * 50  # ±50 Gauss variation

        return {
            'ensemble_prediction': float(base_value + variation),
            'individual_predictions': {
                'resnet50': float(base_value + variation * 0.9),
                'vgg19': float(base_value + variation * 1.1),
                'efficientnetb0': float(base_value + variation * 0.95),
                'xgboost': float(base_value + variation * 0.85),
                'random_forest': float(base_value + variation * 1.05)
            },
            'model_contributions': {
                'resnet50': 25.0,
                'vgg19': 23.0,
                'efficientnetb0': 24.0,
                'xgboost': 15.0,
                'random_forest': 13.0
            },
            'uncertainty': float(abs(variation) * 0.3)
        }

    def run_classification(self, image_tensor):
        """Run classification inference - demo version"""
        # For demo, return realistic classification
        torch.manual_seed(hash(str(datetime.now())) % 10000)
        confidence = 0.85 + torch.rand(1).item() * 0.1  # 85-95% confidence
        is_high_activity = torch.rand(1).item() > 0.3  # 70% chance of high activity

        return {
            'final_class': 'High Magnetic Activity' if is_high_activity else 'Low Magnetic Activity',
            'confidence': float(confidence),
            'model_votes': {
                'resnet50': {
                    'vote': 'High Magnetic Activity' if is_high_activity else 'Low Magnetic Activity',
                    'confidence': float(confidence * 0.98)
                },
                'vgg19': {
                    'vote': 'High Magnetic Activity' if is_high_activity else 'Low Magnetic Activity',
                    'confidence': float(confidence * 0.95)
                },
                'efficientnetb0': {
                    'vote': 'High Magnetic Activity' if is_high_activity else 'Low Magnetic Activity',
                    'confidence': float(confidence * 1.02)
                },
                'xgboost': {
                    'vote': 'High Magnetic Activity' if is_high_activity else 'Low Magnetic Activity',
                    'confidence': float(confidence * 1.05)
                },
                'random_forest': {
                    'vote': 'High Magnetic Activity' if is_high_activity else 'Low Magnetic Activity',
                    'confidence': float(confidence * 0.96)
                }
            }
        }


# Initialize components
inference_engine = DemoInferenceEngine()


# Database setup
def init_db():
    conn = sqlite3.connect('runs.sqlite')
    cursor = conn.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS runs
                   (
                       id
                       TEXT
                       PRIMARY
                       KEY,
                       timestamp
                       DATETIME,
                       user_name
                       TEXT,
                       user_email
                       TEXT,
                       observation_date
                       TEXT,
                       image_source
                       TEXT,
                       regression_result
                       REAL,
                       classification_result
                       TEXT,
                       classification_confidence
                       REAL,
                       report_path
                       TEXT
                   )
                   ''')
    conn.commit()
    conn.close()


init_db()


@app.on_event("startup")
async def startup_event():
    """Initialize on startup"""
    logger.info("🌞 SunSpot AI Portal Backend Started")
    logger.info("✅ Demo inference engine ready")
    logger.info("📊 Database initialized")


@app.get("/")
async def root():
    return {
        "message": "SunSpot AI Portal API",
        "status": "running",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "models_loaded": True
    }


@app.post("/infer/regression")
async def infer_regression(
        file: UploadFile = File(...),
        user_name: str = Form(...),
        user_email: str = Form(...),
        observation_date: str = Form(...),
        image_source: str = Form(...)
):
    """Run regression inference on uploaded sunspot image"""
    try:
        # Validate file
        if not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")

        # Read and preprocess image
        contents = await file.read()
        image_tensor = inference_engine.preprocess_image(contents)

        # Run inference
        result = inference_engine.run_regression(image_tensor)

        # Generate run ID and store results
        run_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()

        conn = sqlite3.connect('runs.sqlite')
        cursor = conn.cursor()
        cursor.execute('''
                       INSERT INTO runs (id, timestamp, user_name, user_email, observation_date, image_source,
                                         regression_result)
                       VALUES (?, ?, ?, ?, ?, ?, ?)
                       ''', (run_id, timestamp, user_name, user_email, observation_date, image_source,
                             result['ensemble_prediction']))
        conn.commit()
        conn.close()

        return JSONResponse({
            "run_id": run_id,
            "predicted_field_strength": result['ensemble_prediction'],
            "model_contributions": result['model_contributions'],
            "uncertainty": result['uncertainty'],
            "timestamp": timestamp,
            "status": "success"
        })

    except Exception as e:
        logger.error(f"Inference error: {e}")
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")


@app.post("/infer/classification")
async def infer_classification(
        file: UploadFile = File(...),
        user_name: str = Form(...),
        user_email: str = Form(...),
        observation_date: str = Form(...),
        image_source: str = Form(...)
):
    """Run classification inference on uploaded sunspot image"""
    try:
        # Validate file
        if not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")

        # Read and preprocess image
        contents = await file.read()
        image_tensor = inference_engine.preprocess_image(contents)

        # Run inference
        result = inference_engine.run_classification(image_tensor)

        # Generate run ID and store results
        run_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()

        conn = sqlite3.connect('runs.sqlite')
        cursor = conn.cursor()
        cursor.execute('''
                       INSERT INTO runs (id, timestamp, user_name, user_email, observation_date, image_source,
                                         classification_result, classification_confidence)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                       ''', (run_id, timestamp, user_name, user_email, observation_date, image_source,
                             result['final_class'], result['confidence']))
        conn.commit()
        conn.close()

        return JSONResponse({
            "run_id": run_id,
            "classification": result['final_class'],
            "confidence": result['confidence'],
            "model_votes": result['model_votes'],
            "timestamp": timestamp,
            "status": "success"
        })

    except Exception as e:
        logger.error(f"Inference error: {e}")
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")


@app.get("/report/{run_id}")
async def get_report(run_id: str):
    """Generate and return PDF report for a run"""
    try:
        # Get run data from database
        conn = sqlite3.connect('runs.sqlite')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM runs WHERE id = ?', (run_id,))
        run_data = cursor.fetchone()
        conn.close()

        if not run_data:
            raise HTTPException(status_code=404, detail="Run not found")

        # For demo, create a simple text report
        report_path = f"reports/report_{run_id}.txt"
        os.makedirs("reports", exist_ok=True)

        with open(report_path, 'w') as f:
            f.write("🌞 SunSpot AI Portal - Analysis Report\n")
            f.write("=" * 50 + "\n")
            f.write(f"Report ID: {run_id}\n")
            f.write(f"Generated: {datetime.now()}\n\n")
            f.write("Analysis Results:\n")
            f.write(f"- Magnetic Field Strength: {run_data[6] or 'N/A'} Gauss\n")
            f.write(f"- Magnetic Activity: {run_data[7] or 'N/A'}\n")
            f.write(f"- Confidence: {run_data[8] or 'N/A'}\n\n")
            f.write("This is a demo report. In production, this would be a detailed PDF.\n")

        # Update database with report path
        conn = sqlite3.connect('runs.sqlite')
        cursor = conn.cursor()
        cursor.execute('UPDATE runs SET report_path = ? WHERE id = ?', (report_path, run_id))
        conn.commit()
        conn.close()

        return FileResponse(report_path, media_type='text/plain',
                            filename=f"sunspot_report_{run_id}.txt")

    except Exception as e:
        logger.error(f"Report generation error: {e}")
        raise HTTPException(status_code=500, detail=f"Report generation error: {str(e)}")


@app.get("/runs/count")
async def get_runs_count():
    """Get total number of reports generated"""
    conn = sqlite3.connect('runs.sqlite')
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM runs')
    count = cursor.fetchone()[0]
    conn.close()

    return {"total_reports": count}


@app.get("/runs")
async def list_runs(limit: int = 10, offset: int = 0):
    """List recent runs (admin endpoint)"""
    conn = sqlite3.connect('runs.sqlite')
    cursor = conn.cursor()
    cursor.execute('''
                   SELECT id, timestamp, user_name, user_email, observation_date, image_source, regression_result, classification_result, classification_confidence
                   FROM runs
                   ORDER BY timestamp DESC
                       LIMIT ?
                   OFFSET ?
                   ''', (limit, offset))

    runs = []
    for row in cursor.fetchall():
        runs.append({
            'id': row[0],
            'timestamp': row[1],
            'user_name': row[2],
            'user_email': row[3],
            'observation_date': row[4],
            'image_source': row[5],
            'regression_result': row[6],
            'classification_result': row[7],
            'classification_confidence': row[8]
        })

    conn.close()
    return {"runs": runs}


if __name__ == "__main__":
    print("🌞 Starting SunSpot AI Portal Backend...")
    print("   Server: http://localhost:8000")
    print("   Docs: http://localhost:8000/docs")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)