"""
Weather Data Visualizer - Main Entry Point

An offline data visualization tool for weather datasets.
Processes temperature, humidity, and rainfall data to generate insightful visualizations.
"""

import sys
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

from cli import main

if __name__ == '__main__':
    main()
