"""
Weather Data Visualizer Module

This module creates various types of visualizations for weather data.
"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
import numpy as np
import seaborn as sns
from pathlib import Path
from typing import Optional, List


class WeatherVisualizer:
    """Create visualizations for weather data."""

    def __init__(self, style: str = 'seaborn-v0_8-darkgrid'):
        """
        Initialize the visualizer.

        Args:
            style: Matplotlib style to use
        """
        # Set style
        try:
            plt.style.use(style)
        except:
            # Fallback to default if style not available
            plt.style.use('default')

        # Set color palette
        self.colors = {
            'temperature': '#FF6B6B',
            'humidity': '#4ECDC4',
            'rainfall': '#45B7D1'
        }

    def create_time_series(
        self,
        data: pd.DataFrame,
        metrics: List[str] = ['temperature', 'humidity', 'rainfall'],
        title: str = 'Weather Metrics Over Time',
        figsize: tuple = (14, 8)
    ) -> plt.Figure:
        """
        Create time series plots for weather metrics.

        Args:
            data: DataFrame with weather data
            metrics: List of metrics to plot
            title: Plot title
            figsize: Figure size (width, height)

        Returns:
            Matplotlib figure object
        """
        # Create subplots
        n_metrics = len(metrics)
        fig, axes = plt.subplots(n_metrics, 1, figsize=figsize, sharex=True)

        # Handle single metric case
        if n_metrics == 1:
            axes = [axes]

        # Sort data by date
        data_sorted = data.sort_values('date')

        # Plot each metric
        for idx, metric in enumerate(metrics):
            if metric in data_sorted.columns:
                axes[idx].plot(
                    data_sorted['date'],
                    data_sorted[metric],
                    color=self.colors.get(metric, '#333333'),
                    linewidth=2,
                    alpha=0.8
                )

                # Add rolling average
                if len(data_sorted) > 7:
                    rolling_avg = data_sorted[metric].rolling(window=7, center=True).mean()
                    axes[idx].plot(
                        data_sorted['date'],
                        rolling_avg,
                        color='darkred' if metric == 'temperature' else 'darkblue',
                        linestyle='--',
                        linewidth=1.5,
                        alpha=0.6,
                        label='7-day avg'
                    )

                axes[idx].set_ylabel(metric.capitalize(), fontsize=11, fontweight='bold')
                axes[idx].grid(True, alpha=0.3)
                axes[idx].legend(loc='upper right')

                # Format y-axis
                axes[idx].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1f}'))

        # Format x-axis
        axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        axes[-1].xaxis.set_major_locator(mdates.AutoDateLocator())
        plt.setp(axes[-1].xaxis.get_majorticklabels(), rotation=45, ha='right')

        # Set main title
        fig.suptitle(title, fontsize=16, fontweight='bold', y=0.995)
        axes[-1].set_xlabel('Date', fontsize=11, fontweight='bold')

        plt.tight_layout()
        return fig

    def create_heatmap(
        self,
        data: pd.DataFrame,
        metric: str = 'temperature',
        title: Optional[str] = None,
        figsize: tuple = (12, 8)
    ) -> plt.Figure:
        """
        Create a heatmap showing metric variation by day and month.

        Args:
            data: DataFrame with weather data
            metric: Metric to visualize
            title: Plot title
            figsize: Figure size

        Returns:
            Matplotlib figure object
        """
        # Prepare data
        data_copy = data.copy()
        data_copy['month'] = data_copy['date'].dt.month
        data_copy['day'] = data_copy['date'].dt.day

        # Pivot data for heatmap
        heatmap_data = data_copy.pivot_table(
            values=metric,
            index='day',
            columns='month',
            aggfunc='mean'
        )

        # Create figure
        fig, ax = plt.subplots(figsize=figsize)

        # Create heatmap
        sns.heatmap(
            heatmap_data,
            cmap='YlOrRd' if metric == 'temperature' else 'Blues',
            annot=False,
            fmt='.1f',
            cbar_kws={'label': metric.capitalize()},
            ax=ax
        )

        # Customize
        ax.set_xlabel('Month', fontsize=12, fontweight='bold')
        ax.set_ylabel('Day of Month', fontsize=12, fontweight='bold')
        ax.set_title(
            title or f'{metric.capitalize()} Heatmap by Day and Month',
            fontsize=14,
            fontweight='bold',
            pad=20
        )

        # Month labels
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        month_labels = [month_names[int(m)-1] for m in heatmap_data.columns]
        ax.set_xticklabels(month_labels, rotation=0)

        plt.tight_layout()
        return fig

    def create_bar_chart(
        self,
        data: pd.DataFrame,
        group_by: str = 'region',
        metrics: List[str] = ['temperature', 'humidity', 'rainfall'],
        title: str = 'Average Weather Metrics by Region',
        figsize: tuple = (12, 6)
    ) -> plt.Figure:
        """
        Create bar charts comparing metrics across groups.

        Args:
            data: DataFrame with weather data
            group_by: Column to group by
            metrics: List of metrics to compare
            title: Plot title
            figsize: Figure size

        Returns:
            Matplotlib figure object
        """
        if group_by not in data.columns:
            raise ValueError(f"Column '{group_by}' not found in data")

        # Calculate averages by group
        grouped_data = data.groupby(group_by)[metrics].mean()

        # Create figure
        fig, ax = plt.subplots(figsize=figsize)

        # Plot grouped bars
        grouped_data.plot(kind='bar', ax=ax, width=0.8, alpha=0.8)

        # Customize
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        ax.set_xlabel(group_by.capitalize(), fontsize=12, fontweight='bold')
        ax.set_ylabel('Average Value', fontsize=12, fontweight='bold')
        ax.legend(title='Metrics', loc='upper right')
        ax.grid(True, alpha=0.3, axis='y')

        # Rotate x-labels
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')

        plt.tight_layout()
        return fig

    def create_comparison_plot(
        self,
        data: pd.DataFrame,
        region_column: str = 'region',
        metric: str = 'temperature',
        title: Optional[str] = None,
        figsize: tuple = (14, 6)
    ) -> plt.Figure:
        """
        Create a comparison plot showing metric trends for different regions.

        Args:
            data: DataFrame with weather data
            region_column: Column containing region names
            metric: Metric to compare
            title: Plot title
            figsize: Figure size

        Returns:
            Matplotlib figure object
        """
        if region_column not in data.columns:
            raise ValueError(f"Column '{region_column}' not found in data")

        # Create figure
        fig, ax = plt.subplots(figsize=figsize)

        # Sort by date
        data_sorted = data.sort_values('date')

        # Plot each region
        regions = data_sorted[region_column].unique()
        for region in regions:
            region_data = data_sorted[data_sorted[region_column] == region]
            ax.plot(
                region_data['date'],
                region_data[metric],
                label=region,
                linewidth=2,
                alpha=0.7
            )

        # Customize
        ax.set_title(
            title or f'{metric.capitalize()} Comparison by Region',
            fontsize=14,
            fontweight='bold',
            pad=20
        )
        ax.set_xlabel('Date', fontsize=12, fontweight='bold')
        ax.set_ylabel(metric.capitalize(), fontsize=12, fontweight='bold')
        ax.legend(loc='best')
        ax.grid(True, alpha=0.3)

        # Format x-axis
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        ax.xaxis.set_major_locator(mdates.AutoDateLocator())
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')

        plt.tight_layout()
        return fig

    def create_distribution_plot(
        self,
        data: pd.DataFrame,
        metrics: List[str] = ['temperature', 'humidity', 'rainfall'],
        title: str = 'Distribution of Weather Metrics',
        figsize: tuple = (14, 5)
    ) -> plt.Figure:
        """
        Create distribution plots (histograms) for metrics.

        Args:
            data: DataFrame with weather data
            metrics: List of metrics to plot
            title: Plot title
            figsize: Figure size

        Returns:
            Matplotlib figure object
        """
        n_metrics = len(metrics)
        fig, axes = plt.subplots(1, n_metrics, figsize=figsize)

        # Handle single metric case
        if n_metrics == 1:
            axes = [axes]

        for idx, metric in enumerate(metrics):
            if metric in data.columns:
                axes[idx].hist(
                    data[metric].dropna(),
                    bins=30,
                    color=self.colors.get(metric, '#333333'),
                    alpha=0.7,
                    edgecolor='black'
                )

                axes[idx].set_xlabel(metric.capitalize(), fontsize=11, fontweight='bold')
                axes[idx].set_ylabel('Frequency', fontsize=11, fontweight='bold')
                axes[idx].set_title(f'{metric.capitalize()} Distribution', fontsize=12)
                axes[idx].grid(True, alpha=0.3, axis='y')

        fig.suptitle(title, fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        return fig

    @staticmethod
    def save_figure(fig: plt.Figure, output_path: str, format: str = 'png', dpi: int = 300):
        """
        Save a figure to file.

        Args:
            fig: Matplotlib figure object
            output_path: Path to save the figure
            format: Output format ('png' or 'pdf')
            dpi: Resolution in dots per inch
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        fig.savefig(
            output_path,
            format=format,
            dpi=dpi,
            bbox_inches='tight',
            facecolor='white'
        )

        print(f"✓ Saved visualization to {output_path}")

    @staticmethod
    def close_all():
        """Close all open figures to free memory."""
        plt.close('all')
