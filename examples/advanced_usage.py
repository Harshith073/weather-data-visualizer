"""
Advanced Usage Example

This script demonstrates advanced features including custom filtering,
multiple export formats, and comprehensive analysis.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from data_processor import WeatherDataProcessor
from visualizer import WeatherVisualizer


def analyze_region(processor, visualizer, region_name, output_dir):
    """Perform comprehensive analysis for a specific region."""
    print(f"\nAnalyzing {region_name}...")

    # Filter data
    filtered_data = processor.filter_data(regions=[region_name])

    # Create output directory
    region_dir = Path(output_dir) / region_name.lower()
    region_dir.mkdir(parents=True, exist_ok=True)

    # Generate all plot types
    print(f"  - Time series...")
    fig1 = visualizer.create_time_series(
        filtered_data,
        title=f'{region_name} Region - Weather Trends 2023'
    )
    visualizer.save_figure(fig1, region_dir / 'timeseries.pdf', format='pdf')

    print(f"  - Heatmaps...")
    for metric in ['temperature', 'humidity', 'rainfall']:
        fig = visualizer.create_heatmap(
            filtered_data,
            metric=metric,
            title=f'{region_name} - {metric.capitalize()} Patterns'
        )
        visualizer.save_figure(fig, region_dir / f'heatmap_{metric}.png')

    print(f"  - Distribution...")
    fig3 = visualizer.create_distribution_plot(
        filtered_data,
        title=f'{region_name} - Weather Metrics Distribution'
    )
    visualizer.save_figure(fig3, region_dir / 'distribution.png')

    visualizer.close_all()

    print(f"  ✓ Analysis complete for {region_name}")


def compare_seasons(processor, visualizer, output_dir):
    """Compare weather patterns across different seasons."""
    print("\nComparing seasons...")

    seasons = {
        'Winter': ('2023-12-01', '2023-12-31'),
        'Spring': ('2023-03-01', '2023-05-31'),
        'Summer': ('2023-06-01', '2023-08-31'),
        'Fall': ('2023-09-01', '2023-11-30')
    }

    season_dir = Path(output_dir) / 'seasonal_analysis'
    season_dir.mkdir(parents=True, exist_ok=True)

    for season_name, (start_date, end_date) in seasons.items():
        print(f"  - {season_name}...")

        data = processor.filter_data(start_date=start_date, end_date=end_date)

        fig = visualizer.create_time_series(
            data,
            title=f'{season_name} 2023 Weather Patterns'
        )
        visualizer.save_figure(
            fig,
            season_dir / f'{season_name.lower()}.png'
        )

    visualizer.close_all()
    print("  ✓ Seasonal comparison complete")


def extreme_weather_analysis(processor):
    """Identify extreme weather events."""
    print("\nExtreme Weather Analysis:")

    data = processor.data

    # Find extreme temperatures
    max_temp_idx = data['temperature'].idxmax()
    min_temp_idx = data['temperature'].idxmin()

    print(f"\n  Hottest day:")
    print(f"    Date: {data.loc[max_temp_idx, 'date']}")
    print(f"    Temperature: {data.loc[max_temp_idx, 'temperature']:.1f}°C")
    print(f"    Region: {data.loc[max_temp_idx, 'region']}")

    print(f"\n  Coldest day:")
    print(f"    Date: {data.loc[min_temp_idx, 'date']}")
    print(f"    Temperature: {data.loc[min_temp_idx, 'temperature']:.1f}°C")
    print(f"    Region: {data.loc[min_temp_idx, 'region']}")

    # Find heaviest rainfall
    max_rain_idx = data['rainfall'].idxmax()
    print(f"\n  Heaviest rainfall:")
    print(f"    Date: {data.loc[max_rain_idx, 'date']}")
    print(f"    Rainfall: {data.loc[max_rain_idx, 'rainfall']:.1f}mm")
    print(f"    Region: {data.loc[max_rain_idx, 'region']}")

    # Count rainy days
    rainy_days = len(data[data['rainfall'] > 0])
    print(f"\n  Total rainy days: {rainy_days} ({rainy_days/len(data)*100:.1f}%)")


def main():
    print("="*60)
    print("Weather Data Visualizer - Advanced Usage Example")
    print("="*60)

    # Initialize
    processor = WeatherDataProcessor('data/weather_data.csv')
    visualizer = WeatherVisualizer()

    # Extreme weather analysis
    extreme_weather_analysis(processor)

    # Per-region analysis
    print("\n" + "="*60)
    print("Regional Analysis")
    print("="*60)

    for region in ['North', 'South']:
        analyze_region(processor, visualizer, region, 'output/regional_analysis')

    # Seasonal comparison
    print("\n" + "="*60)
    print("Seasonal Analysis")
    print("="*60)

    compare_seasons(processor, visualizer, 'output')

    # Regional comparison plots
    print("\n" + "="*60)
    print("Creating Regional Comparisons")
    print("="*60)

    for metric in ['temperature', 'humidity', 'rainfall']:
        print(f"  - {metric.capitalize()} comparison...")
        fig = visualizer.create_comparison_plot(
            processor.data,
            metric=metric,
            title=f'Regional {metric.capitalize()} Comparison 2023'
        )
        visualizer.save_figure(
            fig,
            f'output/comparison_{metric}.pdf',
            format='pdf'
        )

    visualizer.close_all()

    print("\n" + "="*60)
    print("✓ Advanced analysis completed!")
    print("  Check output/regional_analysis/ and output/seasonal_analysis/")
    print("="*60)


if __name__ == '__main__':
    main()
