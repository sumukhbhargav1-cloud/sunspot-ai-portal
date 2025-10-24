#!/usr/bin/env python3
"""
Complete SunSpot AI Portal System Starter
Starts both backend and frontend
"""

import subprocess
import sys
import time
import threading
import webbrowser
from pathlib import Path


def start_backend():
    """Start the backend server in a separate thread"""

    def run_backend():
        subprocess.run([sys.executable, "start_backend.py"])

    backend_thread = threading.Thread(target=run_backend, daemon=True)
    backend_thread.start()
    print("✅ Backend server starting...")
    return backend_thread


def start_frontend():
    """Start the frontend development server"""
    frontend_dir = Path("src/frontend")

    if not frontend_dir.exists():
        print("❌ Frontend directory not found")
        return False

    # Install dependencies if needed
    print("📦 Checking frontend dependencies...")
    subprocess.run(["npm", "install"], cwd=frontend_dir, capture_output=True)

    # Start dev server
    print("🚀 Starting frontend development server...")
    try:
        subprocess.run(["npm", "run", "dev"], cwd=frontend_dir, check=True)
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to start frontend")
        return False


def main():
    print("🌞 SunSpot AI Portal - Complete System")
    print("=" * 50)

    # Start backend
    backend_thread = start_backend()

    # Wait a bit for backend to start
    time.sleep(3)

    # Open browser to backend docs
    print("🌐 Opening backend documentation...")
    webbrowser.open("http://localhost:8000/docs")

    # Start frontend
    print("\n🎨 Starting frontend...")
    print("   Frontend will be at: http://localhost:3000")
    print("   Backend is at: http://localhost:8000")
    print("-" * 50)

    start_frontend()


if __name__ == "__main__":
    main()