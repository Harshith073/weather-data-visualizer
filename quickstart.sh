#!/bin/bash

# Weather Data Visualizer - Quick Start Script
# This script sets up the environment and runs a demo

echo "========================================"
echo "Weather Data Visualizer - Quick Start"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python found: $(python3 --version)"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✓ Dependencies installed"
echo ""

# Generate sample data if it doesn't exist
if [ ! -f "data/weather_data.csv" ]; then
    echo "Generating sample data..."
    python3 generate_sample_data.py
    echo "✓ Sample data generated"
    echo ""
fi

# Run a demo
echo "========================================"
echo "Running Demo"
echo "========================================"
echo ""

echo "Demo 1: Time series plot with summary statistics"
python3 main.py data/weather_data.csv -p timeseries --summary

echo ""
echo "Demo 2: Multiple plot types with filtering"
python3 main.py data/weather_data.csv -p heatmap bar --regions North South

echo ""
echo "========================================"
echo "✓ Quick start complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "  1. Check the 'output/' directory for generated visualizations"
echo "  2. Try running: python main.py --help"
echo "  3. Explore examples: python examples/basic_usage.py"
echo "  4. Read README.md for full documentation"
echo ""
