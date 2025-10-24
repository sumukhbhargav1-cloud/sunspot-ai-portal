#!/usr/bin/env python3
"""
Startup script for SunSpot AI Portal Backend
Fixes Python path issues
"""

import sys
import os

# Add src to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(project_root, 'src')
if src_path not in sys.path:
    sys.path.insert(0, src_path)

print(f"✅ Python path configured")
print(f"   Project root: {project_root}")
print(f"   Source path: {src_path}")

# Now import and start the backend
from app.main import app
import uvicorn

if __name__ == "__main__":
    print("🌞 Starting SunSpot AI Portal Backend...")
    print("   Server: http://localhost:8000")
    print("   Docs: http://localhost:8000/docs")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)