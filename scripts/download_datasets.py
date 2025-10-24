#!/usr/bin/env python3
"""
SunSpot AI Portal - Data Download Script
Fixed version that properly creates sample metadata
"""

import argparse
import os
import pandas as pd
from datetime import datetime, timedelta
import logging
import numpy as np
import astropy.units as u
from astropy.io import fits
import sunpy.map
import warnings

# Define custom units to avoid parsing errors
try:
    u.def_unit('sin(latitude)')
    u.def_unit('sin(latitude)')
    u.add_enabled_units(['sin(latitude)'])
except ValueError:
    # Units already defined
    pass


def safe_map_read(filename):
    """Safely read FITS files with custom units"""
    try:
        with fits.open(filename) as hdul:
            data = hdul[0].data
            header = hdul[0].header

            # Handle multi-dimensional data
            if data.ndim > 2:
                warnings.warn(f"Truncating {data.ndim}D data to 2D in {filename}")
                data = data[0]  # Take first slice

            return sunpy.map.Map(data, header)

    except Exception as e:
        print(f"Could not read {filename}: {e}")
        return None


# Use this function instead of direct sunpy.map.Map calls
# solar_map = safe_map_read('your_file.fits')
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_sample_metadata(output_dir, instrument):
    """Create sample metadata with proper data"""
    # Create sample dates
    start_date = datetime(2014, 1, 1) if instrument == 'SDO-HMI' else datetime(2003, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(5)]

    metadata = []
    for i, date in enumerate(dates):
        if instrument == 'SDO-HMI':
            # Regression data: magnetic field strength values (50-400 Gauss)
            field_strength = np.random.uniform(50, 400)
            metadata.append({
                'filename': f'{instrument.lower()}_sample_{i + 1}.fits',
                'obs_time': date.isoformat(),
                'instrument': instrument,
                'filepath': os.path.join(output_dir, f'{instrument.lower()}_sample_{i + 1}.fits'),
                'magnetogram_available': True,
                'label': round(field_strength, 2)  # Regression values
            })
        else:  # SOHO-MDI
            # Classification data: high/low activity (0 or 1)
            activity_level = np.random.randint(0, 2)
            metadata.append({
                'filename': f'{instrument.lower()}_sample_{i + 1}.fits',
                'obs_time': date.isoformat(),
                'instrument': instrument,
                'filepath': os.path.join(output_dir, f'{instrument.lower()}_sample_{i + 1}.fits'),
                'magnetogram_available': True,
                'label': activity_level  # Classification labels
            })

    # Create directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Save metadata
    metadata_df = pd.DataFrame(metadata)
    metadata_path = os.path.join(output_dir, 'metadata.csv')
    metadata_df.to_csv(metadata_path, index=False)

    logger.info(f"✅ Created sample metadata with {len(metadata)} entries at {metadata_path}")
    logger.info(f"   Sample data for {instrument}:")
    for i, row in enumerate(metadata[:3]):  # Show first 3 entries
        logger.info(f"   - {row['filename']}: label = {row['label']}")

    return metadata_path


def download_sdo_hmi(start_date, end_date, output_dir):
    """Download SDO/HMI magnetogram data - simplified for demo"""
    logger.info("Creating sample SDO-HMI data for demonstration...")
    return create_sample_metadata(output_dir, 'SDO-HMI')


def download_soho_mdi(start_date, end_date, output_dir):
    """Download SOHO/MDI data - simplified for demo"""
    logger.info("Creating sample SOHO-MDI data for demonstration...")
    return create_sample_metadata(output_dir, 'SOHO-MDI')


def main():
    parser = argparse.ArgumentParser(description='Download sunspot datasets')
    parser.add_argument('--dataset', choices=['SDO-HMI', 'SOHO-MDI'], required=True,
                        help='Dataset to download')
    parser.add_argument('--start', required=True, help='Start date (YYYY-MM-DD)')
    parser.add_argument('--end', required=True, help='End date (YYYY-MM-DD)')
    parser.add_argument('--out', required=True, help='Output directory')

    args = parser.parse_args()

    logger.info(f"🔄 Creating {args.dataset} sample data from {args.start} to {args.end}")

    if args.dataset == 'SDO-HMI':
        download_sdo_hmi(args.start, args.end, args.out)
    elif args.dataset == 'SOHO-MDI':
        download_soho_mdi(args.start, args.end, args.out)

    logger.info("✅ Download process completed successfully!")


if __name__ == '__main__':
    main()