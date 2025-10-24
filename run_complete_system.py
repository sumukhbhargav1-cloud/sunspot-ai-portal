#!/usr/bin/env python3
"""
Complete SunSpot AI Portal Startup Script
Handles all path issues and starts the system
"""

import sys
import os
import subprocess
import time


def setup_environment():
    """Setup Python environment"""
    print("🔧 Setting up environment...")

    # Add src to Python path
    project_root = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(project_root, 'src')

    if src_path not in sys.path:
        sys.path.insert(0, src_path)

    print(f"✅ Project root: {project_root}")
    print(f"✅ Source path: {src_path}")

    # Check required packages
    try:
        import fastapi, torch, numpy, pandas
        print("✅ All required packages available")
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        return False

    return True


def start_backend():
    """Start the FastAPI backend"""
    print("\n🌞 Starting Backend Server...")

    try:
        # Use the startup script that handles paths
        subprocess.Popen([
            sys.executable, "start_backend.py"
        ])

        print("✅ Backend server started")
        print("   URL: http://localhost:8000")
        print("   Docs: http://localhost:8000/docs")
        return True

    except Exception as e:
        print(f"❌ Failed to start backend: {e}")
        return False


def check_backend():
    """Check if backend is running"""
    import requests
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        return response.status_code == 200
    except:
        return False


def main():
    print("🚀 SunSpot AI Portal - Complete System Startup")
    print("=" * 50)

    # Setup environment
    if not setup_environment():
        print("❌ Environment setup failed")
        return

    # Start backend
    if start_backend():
        print("\n⏳ Waiting for backend to start...")

        # Wait for backend to be ready
        for i in range(30):  # 30 second timeout
            if check_backend():
                print("✅ Backend is ready and responding!")
                break
            time.sleep(1)
        else:
            print("⚠️  Backend might be taking longer to start...")

    print("\n🎯 Next steps:")
    print("1. Backend should be running at http://localhost:8000")
    print("2. Open a NEW terminal and run:")
    print("   cd src/frontend")
    print("   npm run dev")
    print("3. Then open http://localhost:3000 in your browser")
    print("\n💡 Press Ctrl+C to stop the backend")


if __name__ == "__main__":
    main()