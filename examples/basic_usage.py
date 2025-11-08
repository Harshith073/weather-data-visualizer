"""
Basic Usage Example

This script demonstrates basic usage of the Weather Data Visualizer
using the programmatic API.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from data_processor import WeatherDataProcessor
from visualizer import WeatherVisualizer


def main():
    print("="*60)
    print("Weather Data Visualizer - Basic Usage Example")
    print("="*60)
    print()

    # Initialize components
    print("1. Loading data...")
    processor = WeatherDataProcessor('data/weather_data.csv')

    print("\n2. Available regions:", processor.get_available_regions())
    print("   Date range:", processor.get_date_range())

    # Filter data
    print("\n3. Filtering data for summer months...")
    filtered_data = processor.filter_data(
        start_date='2023-06-01',
        end_date='2023-08-31'
    )

    # Display statistics
    print("\n4. Summary statistics:")
    print(processor.get_summary_statistics(filtered_data))

    # Create visualizations
    print("\n5. Creating visualizations...")
    visualizer = WeatherVisualizer()

    # Time series plot
    print("   - Creating time series plot...")
    fig1 = visualizer.create_time_series(
        filtered_data,
        title='Summer Weather Patterns (Jun-Aug 2023)'
    )
    visualizer.save_figure(fig1, 'output/example_timeseries.png')

    # Heatmap
    print("   - Creating temperature heatmap...")
    fig2 = visualizer.create_heatmap(
        filtered_data,
        metric='temperature',
        title='Summer Temperature Heatmap'
    )
    visualizer.save_figure(fig2, 'output/example_heatmap.png')

    # Bar chart
    print("   - Creating regional comparison...")
    fig3 = visualizer.create_bar_chart(
        filtered_data,
        title='Average Summer Metrics by Region'
    )
    visualizer.save_figure(fig3, 'output/example_barchart.png')

    visualizer.close_all()

    print("\n" + "="*60)
    print("✓ Example completed! Check the output/ directory.")
    print("="*60)


if __name__ == '__main__':
    main()
