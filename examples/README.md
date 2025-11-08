# Examples

This directory contains example scripts demonstrating various usage patterns of the Weather Data Visualizer.

## Available Examples

### 1. basic_usage.py
Demonstrates basic functionality including:
- Loading and filtering data
- Creating simple visualizations
- Exporting charts

**Run it:**
```bash
python examples/basic_usage.py
```

### 2. advanced_usage.py
Shows advanced features including:
- Per-region detailed analysis
- Seasonal comparisons
- Extreme weather detection
- Multiple export formats (PNG and PDF)

**Run it:**
```bash
python examples/advanced_usage.py
```

## What You'll Learn

- How to use the `WeatherDataProcessor` class programmatically
- How to create custom visualizations with `WeatherVisualizer`
- Different ways to filter and analyze weather data
- How to export visualizations in various formats
- Best practices for organizing analysis outputs

## Output

Running these examples will create visualizations in the `output/` directory:

```
output/
├── example_timeseries.png
├── example_heatmap.png
├── example_barchart.png
├── regional_analysis/
│   ├── north/
│   └── south/
└── seasonal_analysis/
    ├── winter.png
    ├── spring.png
    ├── summer.png
    └── fall.png
```

## Customization

Feel free to modify these examples to:
- Analyze different date ranges
- Focus on specific regions
- Create custom visualizations
- Combine multiple analysis approaches
