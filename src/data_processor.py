"""
Weather Data Processor Module

This module handles loading, filtering, and processing weather data from CSV files.
"""

import pandas as pd
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Tuple


class WeatherDataProcessor:
    """Process and filter weather data from CSV files."""

    def __init__(self, csv_path: str):
        """
        Initialize the processor with a CSV file.

        Args:
            csv_path: Path to the weather data CSV file
        """
        self.csv_path = Path(csv_path)
        self.data = None
        self._load_data()

    def _load_data(self):
        """Load weather data from CSV file."""
        try:
            self.data = pd.read_csv(self.csv_path)

            # Convert date column to datetime
            if 'date' in self.data.columns:
                self.data['date'] = pd.to_datetime(self.data['date'])

            # Validate required columns
            required_columns = ['date', 'temperature', 'humidity', 'rainfall']
            missing_columns = [col for col in required_columns if col not in self.data.columns]

            if missing_columns:
                raise ValueError(f"Missing required columns: {missing_columns}")

            print(f"✓ Loaded {len(self.data)} records from {self.csv_path.name}")

        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {self.csv_path}")
        except Exception as e:
            raise Exception(f"Error loading data: {str(e)}")

    def filter_by_date_range(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> pd.DataFrame:
        """
        Filter data by date range.

        Args:
            start_date: Start date in 'YYYY-MM-DD' format
            end_date: End date in 'YYYY-MM-DD' format

        Returns:
            Filtered DataFrame
        """
        filtered_data = self.data.copy()

        if start_date:
            start = pd.to_datetime(start_date)
            filtered_data = filtered_data[filtered_data['date'] >= start]

        if end_date:
            end = pd.to_datetime(end_date)
            filtered_data = filtered_data[filtered_data['date'] <= end]

        print(f"✓ Filtered to {len(filtered_data)} records by date range")
        return filtered_data

    def filter_by_region(self, regions: List[str]) -> pd.DataFrame:
        """
        Filter data by region(s).

        Args:
            regions: List of region names to include

        Returns:
            Filtered DataFrame
        """
        if 'region' not in self.data.columns:
            print("Warning: No 'region' column found in data")
            return self.data.copy()

        filtered_data = self.data[self.data['region'].isin(regions)]
        print(f"✓ Filtered to {len(filtered_data)} records for regions: {', '.join(regions)}")
        return filtered_data

    def filter_data(
        self,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        regions: Optional[List[str]] = None
    ) -> pd.DataFrame:
        """
        Apply multiple filters to the data.

        Args:
            start_date: Start date in 'YYYY-MM-DD' format
            end_date: End date in 'YYYY-MM-DD' format
            regions: List of region names

        Returns:
            Filtered DataFrame
        """
        filtered_data = self.data.copy()

        # Apply date filter
        if start_date or end_date:
            if start_date:
                start = pd.to_datetime(start_date)
                filtered_data = filtered_data[filtered_data['date'] >= start]
            if end_date:
                end = pd.to_datetime(end_date)
                filtered_data = filtered_data[filtered_data['date'] <= end]

        # Apply region filter
        if regions and 'region' in filtered_data.columns:
            filtered_data = filtered_data[filtered_data['region'].isin(regions)]

        print(f"✓ Filtered to {len(filtered_data)} records")
        return filtered_data

    def get_summary_statistics(self, data: Optional[pd.DataFrame] = None) -> pd.DataFrame:
        """
        Get summary statistics for weather data.

        Args:
            data: DataFrame to analyze (uses all data if None)

        Returns:
            DataFrame with summary statistics
        """
        if data is None:
            data = self.data

        numeric_columns = ['temperature', 'humidity', 'rainfall']
        return data[numeric_columns].describe()

    def get_available_regions(self) -> List[str]:
        """Get list of unique regions in the dataset."""
        if 'region' in self.data.columns:
            return sorted(self.data['region'].unique().tolist())
        return []

    def get_date_range(self) -> Tuple[str, str]:
        """Get the date range of the dataset."""
        min_date = self.data['date'].min().strftime('%Y-%m-%d')
        max_date = self.data['date'].max().strftime('%Y-%m-%d')
        return min_date, max_date
