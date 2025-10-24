#!/usr/bin/env python3
"""
SunSpot AI Portal - Directory Setup Script
Creates the necessary directory structure for the project
"""

import os
import argparse

def create_directory_structure(base_dir='.'):
    """Create the complete directory structure"""
    
    directories = [
        'data/raw/SDO-HMI',
        'data/raw/SOHO-MDI', 
        'data/processed/SDO-HMI',
        'data/processed/SOHO-MDI',
        'data/processed/features',
        'models',
        'logs',
        'reports',
        'configs',
        'notebooks',
        'scripts',
        'tests',
        'src/app',
        'src/data', 
        'src/models',
        'src/reports',
        'src/utils',
        'src/frontend/src',
        'src/frontend/public',
        'src/frontend/src/components',
        'src/frontend/src/pages',
        'src/frontend/src/services',
    ]
    
    for directory in directories:
        path = os.path.join(base_dir, directory)
        os.makedirs(path, exist_ok=True)
        print(f"Created: {path}")
    
    # Create empty __init__.py files for Python packages
    init_dirs = [
        'src',
        'src/app',
        'src/data',
        'src/models', 
        'src/reports',
        'src/utils',
        'tests'
    ]
    
    for init_dir in init_dirs:
        init_file = os.path.join(base_dir, init_dir, '__init__.py')
        with open(init_file, 'w') as f:
            f.write('')
        print(f"Created: {init_file}")

def main():
    parser = argparse.ArgumentParser(description='Create project directory structure')
    parser.add_argument('--base-dir', default='.', help='Base directory for the project')
    
    args = parser.parse_args()
    
    print("Creating SunSpot AI Portal directory structure...")
    create_directory_structure(args.base_dir)
    print("Directory structure created successfully!")

if __name__ == '__main__':
    main()