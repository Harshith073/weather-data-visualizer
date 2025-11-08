"""
Setup script for Weather Data Visualizer
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_path = Path(__file__).parent / "README.md"
long_description = readme_path.read_text() if readme_path.exists() else ""

setup(
    name="weather-data-visualizer",
    version="1.0.0",
    description="Offline weather data visualization tool with pandas and matplotlib",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="your.email@example.com",
    url="https://github.com/yourusername/weather-data-visualizer",
    packages=find_packages(),
    package_dir={"": "src"},
    install_requires=[
        "pandas>=2.0.0",
        "matplotlib>=3.7.0",
        "seaborn>=0.12.0",
        "numpy>=1.24.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "weather-viz=cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Visualization",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    keywords="weather data visualization analytics pandas matplotlib",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/weather-data-visualizer/issues",
        "Source": "https://github.com/yourusername/weather-data-visualizer",
    },
)
