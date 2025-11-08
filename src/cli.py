"""
Command-Line Interface for Weather Data Visualizer

This module provides an interactive CLI for the weather visualization tool.
"""

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from data_processor import WeatherDataProcessor
from visualizer import WeatherVisualizer


class WeatherCLI:
    """Interactive command-line interface for weather data visualization."""

    def __init__(self):
        """Initialize the CLI."""
        self.processor = None
        self.visualizer = WeatherVisualizer()

    def run(self, args):
        """
        Run the CLI with provided arguments.

        Args:
            args: Parsed command-line arguments
        """
        try:
            # Load data
            print(f"\n{'='*60}")
            print("Weather Data Visualizer")
            print(f"{'='*60}\n")

            self.processor = WeatherDataProcessor(args.input)

            # Display dataset info
            self._display_dataset_info()

            # Filter data
            filtered_data = self.processor.filter_data(
                start_date=args.start_date,
                end_date=args.end_date,
                regions=args.regions
            )

            if len(filtered_data) == 0:
                print("\n⚠ No data matches the specified filters!")
                return

            # Display summary statistics
            if args.summary:
                print("\n" + "="*60)
                print("Summary Statistics")
                print("="*60)
                print(self.processor.get_summary_statistics(filtered_data))

            # Create visualizations
            if args.plot_type:
                self._create_visualizations(filtered_data, args)

            print(f"\n{'='*60}")
            print("✓ All operations completed successfully!")
            print(f"{'='*60}\n")

        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")
            sys.exit(1)

    def _display_dataset_info(self):
        """Display information about the loaded dataset."""
        print("Dataset Information:")
        print(f"  • Total records: {len(self.processor.data)}")

        date_range = self.processor.get_date_range()
        print(f"  • Date range: {date_range[0]} to {date_range[1]}")

        regions = self.processor.get_available_regions()
        if regions:
            print(f"  • Regions: {', '.join(regions)}")

        print()

    def _create_visualizations(self, data, args):
        """Create and save visualizations based on user arguments."""
        output_path = Path(args.output)
        output_path.mkdir(parents=True, exist_ok=True)

        print("\nCreating visualizations...")

        plot_types = args.plot_type

        for plot_type in plot_types:
            try:
                if plot_type == 'timeseries':
                    self._create_timeseries(data, output_path, args)

                elif plot_type == 'heatmap':
                    self._create_heatmap(data, output_path, args)

                elif plot_type == 'bar':
                    self._create_barchart(data, output_path, args)

                elif plot_type == 'comparison':
                    self._create_comparison(data, output_path, args)

                elif plot_type == 'distribution':
                    self._create_distribution(data, output_path, args)

                elif plot_type == 'all':
                    self._create_all_plots(data, output_path, args)

            except Exception as e:
                print(f"⚠ Error creating {plot_type} plot: {str(e)}")

        # Close all figures
        self.visualizer.close_all()

    def _create_timeseries(self, data, output_path, args):
        """Create time series plot."""
        fig = self.visualizer.create_time_series(
            data,
            metrics=['temperature', 'humidity', 'rainfall']
        )
        filename = f"timeseries.{args.format}"
        self.visualizer.save_figure(fig, output_path / filename, format=args.format)

    def _create_heatmap(self, data, output_path, args):
        """Create heatmap."""
        for metric in ['temperature', 'humidity', 'rainfall']:
            if metric in data.columns:
                fig = self.visualizer.create_heatmap(data, metric=metric)
                filename = f"heatmap_{metric}.{args.format}"
                self.visualizer.save_figure(fig, output_path / filename, format=args.format)

    def _create_barchart(self, data, output_path, args):
        """Create bar chart."""
        if 'region' in data.columns:
            fig = self.visualizer.create_bar_chart(data)
            filename = f"bar_chart.{args.format}"
            self.visualizer.save_figure(fig, output_path / filename, format=args.format)
        else:
            print("⚠ Bar chart requires 'region' column in data")

    def _create_comparison(self, data, output_path, args):
        """Create comparison plot."""
        if 'region' in data.columns:
            for metric in ['temperature', 'humidity', 'rainfall']:
                if metric in data.columns:
                    fig = self.visualizer.create_comparison_plot(data, metric=metric)
                    filename = f"comparison_{metric}.{args.format}"
                    self.visualizer.save_figure(fig, output_path / filename, format=args.format)
        else:
            print("⚠ Comparison plot requires 'region' column in data")

    def _create_distribution(self, data, output_path, args):
        """Create distribution plot."""
        fig = self.visualizer.create_distribution_plot(data)
        filename = f"distribution.{args.format}"
        self.visualizer.save_figure(fig, output_path / filename, format=args.format)

    def _create_all_plots(self, data, output_path, args):
        """Create all available plots."""
        self._create_timeseries(data, output_path, args)
        self._create_heatmap(data, output_path, args)
        self._create_barchart(data, output_path, args)
        self._create_comparison(data, output_path, args)
        self._create_distribution(data, output_path, args)


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='Weather Data Visualizer - Analyze and visualize weather data from CSV files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic time series plot
  python main.py data/weather_data.csv -p timeseries

  # Create all plots with date filter
  python main.py data/weather_data.csv -p all --start-date 2023-01-01 --end-date 2023-12-31

  # Filter by region and create comparison plots
  python main.py data/weather_data.csv -p comparison --regions "North" "South"

  # Export as PDF with summary statistics
  python main.py data/weather_data.csv -p all -f pdf --summary

  # Custom output directory
  python main.py data/weather_data.csv -p heatmap -o my_charts/
        """
    )

    # Required arguments
    parser.add_argument(
        'input',
        type=str,
        help='Path to input CSV file containing weather data'
    )

    # Visualization options
    parser.add_argument(
        '-p', '--plot-type',
        type=str,
        nargs='+',
        choices=['timeseries', 'heatmap', 'bar', 'comparison', 'distribution', 'all'],
        help='Type(s) of plots to generate'
    )

    # Filter options
    parser.add_argument(
        '--start-date',
        type=str,
        help='Start date for filtering (YYYY-MM-DD format)'
    )

    parser.add_argument(
        '--end-date',
        type=str,
        help='End date for filtering (YYYY-MM-DD format)'
    )

    parser.add_argument(
        '--regions',
        type=str,
        nargs='+',
        help='Filter by specific region(s)'
    )

    # Output options
    parser.add_argument(
        '-o', '--output',
        type=str,
        default='output',
        help='Output directory for saved plots (default: output/)'
    )

    parser.add_argument(
        '-f', '--format',
        type=str,
        choices=['png', 'pdf'],
        default='png',
        help='Output format for plots (default: png)'
    )

    # Display options
    parser.add_argument(
        '--summary',
        action='store_true',
        help='Display summary statistics'
    )

    return parser.parse_args()


def main():
    """Main entry point for the CLI."""
    args = parse_arguments()
    cli = WeatherCLI()
    cli.run(args)


if __name__ == '__main__':
    main()
