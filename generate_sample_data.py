"""
Generate Sample Weather Data

This script generates realistic sample weather datasets for testing and demonstration.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path


def generate_weather_data(
    start_date: str = "2023-01-01",
    end_date: str = "2023-12-31",
    regions: list = None,
    output_file: str = "data/weather_data.csv"
):
    """
    Generate sample weather data for multiple regions.

    Args:
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format
        regions: List of region names
        output_file: Output CSV file path
    """
    if regions is None:
        regions = ["North", "South", "East", "West", "Central"]

    # Generate date range
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')

    # Prepare data storage
    all_data = []

    # Base parameters for each region (to create variation)
    region_params = {
        "North": {"temp_base": 15, "temp_amp": 10, "humidity_base": 60, "rain_prob": 0.3},
        "South": {"temp_base": 25, "temp_amp": 8, "humidity_base": 70, "rain_prob": 0.4},
        "East": {"temp_base": 20, "temp_amp": 12, "humidity_base": 65, "rain_prob": 0.35},
        "West": {"temp_base": 18, "temp_amp": 15, "humidity_base": 55, "rain_prob": 0.25},
        "Central": {"temp_base": 22, "temp_amp": 10, "humidity_base": 62, "rain_prob": 0.3}
    }

    # Generate data for each region
    for region in regions:
        params = region_params.get(region, {"temp_base": 20, "temp_amp": 10, "humidity_base": 60, "rain_prob": 0.3})

        for i, date in enumerate(date_range):
            # Calculate day of year for seasonal variation
            day_of_year = date.timetuple().tm_yday

            # Temperature with seasonal variation
            seasonal_factor = np.sin(2 * np.pi * day_of_year / 365)
            temp_base = params["temp_base"] + params["temp_amp"] * seasonal_factor
            temperature = temp_base + np.random.normal(0, 2)

            # Humidity (inversely correlated with temperature)
            humidity = params["humidity_base"] - seasonal_factor * 10 + np.random.normal(0, 5)
            humidity = np.clip(humidity, 20, 95)

            # Rainfall (higher probability in certain seasons)
            rain_season_factor = np.sin(2 * np.pi * (day_of_year + 90) / 365)
            rain_probability = params["rain_prob"] + 0.2 * rain_season_factor

            if np.random.random() < rain_probability:
                # Exponential distribution for rainfall amounts
                rainfall = np.random.exponential(scale=10)
                rainfall = np.clip(rainfall, 0.1, 100)
            else:
                rainfall = 0.0

            # Add some random weather events
            if np.random.random() < 0.05:  # 5% chance of extreme weather
                if np.random.random() < 0.5:
                    rainfall = np.random.uniform(50, 150)  # Heavy rain
                else:
                    temperature += np.random.uniform(5, 10)  # Heat wave

            all_data.append({
                'date': date.strftime('%Y-%m-%d'),
                'region': region,
                'temperature': round(temperature, 1),
                'humidity': round(humidity, 1),
                'rainfall': round(rainfall, 1)
            })

    # Create DataFrame
    df = pd.DataFrame(all_data)

    # Ensure output directory exists
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Save to CSV
    df.to_csv(output_file, index=False)
    print(f"✓ Generated {len(df)} records for {len(regions)} regions")
    print(f"✓ Saved to {output_file}")

    # Display sample
    print("\nSample data:")
    print(df.head(10))
    print("\nSummary statistics:")
    print(df.describe())


def generate_simple_dataset(output_file: str = "data/simple_weather_data.csv"):
    """Generate a simpler dataset without regions for basic examples."""
    date_range = pd.date_range(start="2023-01-01", end="2023-12-31", freq='D')

    data = []
    for i, date in enumerate(date_range):
        day_of_year = date.timetuple().tm_yday

        # Seasonal temperature
        seasonal_factor = np.sin(2 * np.pi * day_of_year / 365)
        temperature = 20 + 10 * seasonal_factor + np.random.normal(0, 2)

        # Humidity
        humidity = 65 - seasonal_factor * 10 + np.random.normal(0, 5)
        humidity = np.clip(humidity, 30, 90)

        # Rainfall
        if np.random.random() < 0.3:
            rainfall = np.random.exponential(scale=8)
        else:
            rainfall = 0.0

        data.append({
            'date': date.strftime('%Y-%m-%d'),
            'temperature': round(temperature, 1),
            'humidity': round(humidity, 1),
            'rainfall': round(rainfall, 1)
        })

    df = pd.DataFrame(data)

    # Ensure output directory exists
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_file, index=False)
    print(f"\n✓ Generated simple dataset with {len(df)} records")
    print(f"✓ Saved to {output_file}")


if __name__ == "__main__":
    print("="*60)
    print("Weather Data Generator")
    print("="*60)
    print()

    # Generate main dataset with regions
    generate_weather_data(
        start_date="2023-01-01",
        end_date="2023-12-31",
        output_file="data/weather_data.csv"
    )

    print("\n" + "="*60)

    # Generate simple dataset
    generate_simple_dataset()

    print("\n" + "="*60)
    print("✓ All datasets generated successfully!")
    print("="*60)
