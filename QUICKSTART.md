# Map Scraper - Quick Start Guide

Get up and running with Map Scraper in 5 minutes!

## Installation

```bash
# Clone the repository
git clone https://github.com/your-org/map-scraper.git
cd map-scraper

# Install the package
pip install -e .
```

## Basic Usage

### Command Line

```bash
# Search for restaurants in New York
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --output results.csv
```

### Python Script

```python
from map_scraper import MapScraper, ScraperConfig

config = ScraperConfig(
    location="New York, NY",
    search_query="restaurants",
    max_results=50,
)

scraper = MapScraper(config)
businesses = scraper.scrape()

for business in businesses:
    print(f"{business.name} - {business.email or 'N/A'}")
```

## Export Formats

### CSV Export (Default)

```bash
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --format csv \
  --output businesses.csv
```

### JSON Export

```bash
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --format json \
  --output businesses.json
```

### JSONL Export

```bash
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --format jsonl \
  --output businesses.jsonl
```

## Common Use Cases

### 1. Search with Filters

```bash
map-scraper scrape \
  --location "Austin, TX" \
  --query "coffee" \
  --business-type "Cafe" \
  --max-results 100 \
  --radius 2
```

### 2. Extract with Validation

```bash
map-scraper scrape \
  --location "Seattle, WA" \
  --query "hotels" \
  --validate-emails \
  --no-phone \
  --output hotels.json \
  --format json
```

### 3. Multiple Sources

```bash
# Google Maps
map-scraper scrape \
  --location "Boston, MA" \
  --query "restaurants" \
  --source google_maps \
  --output restaurants_gm.csv

# OpenStreetMap
map-scraper scrape \
  --location "Boston, MA" \
  --query "restaurants" \
  --source openstreetmap \
  --output restaurants_osm.csv
```

## Rate Limiting

Control request rate to respect API quotas:

```bash
map-scraper scrape \
  --location "Denver, CO" \
  --query "gyms" \
  --rate-limit 15  # 15 requests per minute
```

## Debugging

Enable verbose logging:

```bash
map-scraper scrape \
  --location "Chicago, IL" \
  --query "restaurants" \
  --verbose
```

## Configuration File

Generate a configuration template:

```bash
map-scraper config
```

This creates `config-template.yaml` that you can customize.

## Python API Examples

### Basic Scraping

```python
from map_scraper import MapScraper, ScraperConfig, MapSource

config = ScraperConfig(
    location="San Francisco, CA",
    search_query="coffee shops",
    map_source=MapSource.GOOGLE_MAPS,
    max_results=50,
)

scraper = MapScraper(config)
businesses = scraper.scrape()

print(f"Found {len(businesses)} businesses")
for business in businesses:
    print(f"- {business.name}")
```

### Export Results

```python
from map_scraper.export import DataExporter
from map_scraper.models import DataFormat

# Export to CSV
DataExporter.export(businesses, "output.csv", DataFormat.CSV)

# Export to JSON
DataExporter.export(businesses, "output.json", DataFormat.JSON)

# Export to JSONL
DataExporter.export(businesses, "output.jsonl", DataFormat.JSONL)
```

### Filter Results

```python
# High-rated businesses
high_rated = [b for b in businesses if b.rating and b.rating >= 4.5]

# Businesses with email
with_email = [b for b in businesses if b.email]

# Custom filtering
restaurants = [
    b for b in businesses
    if b.category and "restaurant" in b.category.lower()
]
```

## Troubleshooting

### "No businesses found"

Try with different search parameters:

```bash
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --radius 10  # Increase search radius
  --verbose    # Enable debugging
```

### Rate Limit Exceeded

Reduce request rate:

```bash
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --rate-limit 10  # Decrease from default 30
```

### Timeout Errors

Increase timeout:

```bash
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --timeout 60  # Increase from default 30
```

## Next Steps

- Read the [full documentation](README.md)
- Check out [examples](examples/)
- Review [contributing guidelines](CONTRIBUTING.md)
- Visit [GitHub repository](https://github.com/your-org/map-scraper)

## Support

- 📋 Report issues: [GitHub Issues](https://github.com/your-org/map-scraper/issues)
- 💬 Ask questions: [GitHub Discussions](https://github.com/your-org/map-scraper/discussions)
- 📧 Email: support@example.com

Happy scraping! 🗺️
