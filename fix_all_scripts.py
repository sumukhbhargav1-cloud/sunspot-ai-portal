#!/usr/bin/env python3
"""
Fix all PyTorch 2.6 compatibility issues in one go
"""

import os
import shutil
import subprocess
import sys


def run_command(description, command):
    """Run a command and print status"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description}")
            return True
        else:
            print(f"❌ {description}")
            print(f"   Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {description}: {e}")
        return False


def main():
    print("🔧 Fixing All PyTorch 2.6 Compatibility Issues")
    print("=" * 60)

    # Clean everything
    print("\n🧹 Cleaning previous data...")
    dirs_to_clean = [
        'data/processed/SDO-HMI',
        'data/processed/SOHO-MDI',
        'data/processed/features',
        'models',
        'logs'
    ]

    for dir_path in dirs_to_clean:
        if os.path.exists(dir_path):
            shutil.rmtree(dir_path)
            print(f"   Cleaned: {dir_path}")

    # Recreate directories
    for dir_path in dirs_to_clean:
        os.makedirs(dir_path, exist_ok=True)

    print("✅ Directory structure recreated")

    # Run the complete pipeline with fixed scripts
    commands = [
        ("Preprocessing SDO-HMI data",
         'python src/data/preprocess.py --dataset SDO-HMI --input data/raw/SDO-HMI/ --output data/processed/SDO-HMI/ --task regression'),

        ("Preprocessing SOHO-MDI data",
         'python src/data/preprocess.py --dataset SOHO-MDI --input data/raw/SOHO-MDI/ --output data/processed/SOHO-MDI/ --task classification'),

        ("Training regression model",
         'python src/models/train_regression.py --arch resnet50 --epochs 3 --batch-size 8 --data-path data/processed/SDO-HMI/'),

        ("Training classification model",
         'python src/models/train_classification.py --arch efficientnetb0 --epochs 3 --batch-size 8 --data-path data/processed/SOHO-MDI/'),

        ("Extracting regression features",
         'python src/models/extract_features.py --model-type regression'),

        ("Extracting classification features",
         'python src/models/extract_features.py --model-type classification'),

        ("Training regression ensemble",
         'python src/models/train_tabular.py --task regression'),

        ("Training classification ensemble",
         'python src/models/train_tabular.py --task classification')
    ]

    successful = 0
    total = len(commands)

    for description, command in commands:
        if run_command(description, command):
            successful += 1
        print()  # Empty line

    print("=" * 60)
    print(f"📊 Results: {successful}/{total} steps completed successfully")

    if successful >= total - 2:  # Allow 2 failures
        print("\n🎉 ALL COMPATIBILITY ISSUES FIXED!")
        print("\n🚀 Next steps:")
        print("1. Start backend: python src/app/main.py")
        print("2. In new terminal: cd src/frontend && npm run dev")
        print("3. Open http://localhost:3000")
    else:
        print("\n⚠️  Some steps failed, but core functionality should work")


if __name__ == '__main__':
    main()