# Map Scraper 🗺️

An open-source Python tool for extracting business and contact information from map services. Designed to be easy to use, efficient, and respectful of service terms.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

## 📋 Table of Contents

- [Features](#features)
- [Supported Map Sources](#supported-map-sources)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
  - [Command Line Interface](#command-line-interface)
  - [Python API](#python-api)
  - [Configuration](#configuration)
- [Output Formats](#output-formats)
- [Examples](#examples)
- [Architecture](#architecture)
- [Rate Limiting & Ethics](#rate-limiting--ethics)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **Multiple Map Sources**: Support for Google Maps, OpenStreetMap, and Bing Maps
- **Business Information Extraction**: Extract names, locations, contact details, and ratings
- **Email & Contact Extraction**: Automatically extract email addresses and phone numbers
- **Multiple Export Formats**: CSV, JSON, and JSONL support
- **Command-Line Interface**: Easy-to-use CLI with extensive options
- **Rate Limiting**: Built-in rate limiting to respect API quotas
- **Data Validation**: Email validation and data deduplication
- **Comprehensive Logging**: Debug and monitor scraping operations
- **Async Support**: Efficient concurrent requests (future versions)
- **Error Handling**: Robust error handling with retry mechanisms

## 🗺️ Supported Map Sources

| Source | Status | Notes |
|--------|--------|-------|
| **Google Maps** | ✅ Supported | Primary support with search and details |
| **OpenStreetMap** | ✅ Supported | Via Nominatim API |
| **Bing Maps** | 🔄 Planned | Coming in next release |

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### From Source

```bash
# Clone the repository
git clone https://github.com/your-org/map-scraper.git
cd map-scraper

# Install in development mode
pip install -e .

# Or install with dependencies
pip install -r requirements.txt
```

### From PyPI (Future)

```bash
pip install map-scraper
```

## 🚀 Quick Start

### Basic Command Line Usage

```bash
# Search for restaurants in New York
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --output results.csv

# Search with custom parameters
map-scraper scrape \
  --location "San Francisco, CA" \
  --query "coffee shops" \
  --source openstreetmap \
  --radius 2 \
  --max-results 100 \
  --format json
```

### Python API Usage

```python
from map_scraper import MapScraper, ScraperConfig, MapSource

# Create configuration
config = ScraperConfig(
    location="New York, NY",
    search_query="restaurants",
    business_type="Italian",
    map_source=MapSource.GOOGLE_MAPS,
    max_results=50,
)

# Execute scrape
scraper = MapScraper(config)
businesses = scraper.scrape()

# Export results
from map_scraper.export import DataExporter
from map_scraper.models import DataFormat

DataExporter.export(businesses, "output.csv", DataFormat.CSV)

# Process results
for business in businesses:
    print(f"{business.name} - {business.email}")
```

## 📖 Usage

### Command Line Interface

#### Main Commands

```bash
# Show version
map-scraper --version

# Show help
map-scraper --help

# Scrape businesses
map-scraper scrape [OPTIONS]

# Generate configuration template
map-scraper config

# Show version info
map-scraper version
```

#### Scrape Command Options

```bash
map-scraper scrape \
  --location TEXT                    # Search location (required)
  --query TEXT                       # Search query (required)
  --source [google_maps|openstreetmap|bing_maps]  # Map source
  --business-type TEXT               # Business type/category filter
  --radius INTEGER                   # Search radius in km (default: 5)
  --max-results INTEGER              # Maximum results (default: 50)
  --output PATH                      # Output file (default: output.csv)
  --format [csv|json|jsonl]          # Export format (default: csv)
  --timeout INTEGER                  # Request timeout in seconds
  --rate-limit INTEGER               # Requests per minute (default: 30)
  --retry-attempts INTEGER           # Retry attempts (default: 3)
  --no-emails                        # Skip email extraction
  --no-phone                         # Skip phone extraction
  --no-website                       # Skip website extraction
  --no-dedup                         # Skip deduplication
  --validate-emails                  # Validate email addresses
  --headless                         # Use headless browser
  --verbose                          # Enable verbose logging
```

### Python API

#### ScraperConfig

```python
from map_scraper.models import ScraperConfig, MapSource

config = ScraperConfig(
    location="San Francisco, CA",
    search_query="pizza",
    business_type="Restaurant",
    radius_km=5,
    max_results=100,
    map_source=MapSource.GOOGLE_MAPS,
    timeout_seconds=30,
    rate_limit_requests_per_minute=30,
    retry_attempts=3,
    extract_emails=True,
    extract_phone=True,
    extract_website=True,
    deduplicate=True,
    validate_emails=False,
    headless_browser=True,
)
```

#### MapScraper

```python
from map_scraper import MapScraper

scraper = MapScraper(config)
businesses = scraper.scrape()

for business in businesses:
    print(business.to_dict())
```

#### Business Model

```python
from map_scraper.models import Business

business = Business(
    name="Excellent Pizza",
    location="San Francisco, CA",
    latitude=37.7749,
    longitude=-122.4194,
    email="contact@excellentpizza.com",
    phone="+1-415-555-0123",
    website="https://excellentpizza.com",
    category="Italian Restaurant",
    rating=4.8,
    reviews_count=523,
    source="google_maps",
)

# Convert to dictionary
data = business.to_dict()
```

### Configuration

Generate a configuration template:

```bash
map-scraper config
```

Example `config-template.yaml`:

```yaml
scraper:
  source: google_maps
  location: "New York, NY"
  search_query: "restaurants"
  business_type: "Italian restaurant"
  radius_km: 5
  max_results: 50
  timeout_seconds: 30
  rate_limit_requests_per_minute: 30
  retry_attempts: 3
  extract_emails: true
  extract_phone: true
  extract_website: true
  validate_emails: false
  deduplicate: true
  headless_browser: true

export:
  format: csv
  output_path: "businesses.csv"

logging:
  level: INFO
  file: "map_scraper.log"
```

## 📤 Output Formats

### CSV Export

```csv
name,location,address,city,country,latitude,longitude,email,phone,website,category,rating,reviews_count,source,scraped_at
Excellent Pizza,San Francisco CA,123 Main St,San Francisco,USA,37.7749,-122.4194,contact@excellentpizza.com,+1-415-555-0123,https://excellentpizza.com,Italian Restaurant,4.8,523,google_maps,2024-01-15T10:30:00.000000
```

### JSON Export

```json
{
  "metadata": {
    "count": 1,
    "version": "1.0"
  },
  "businesses": [
    {
      "name": "Excellent Pizza",
      "location": "San Francisco, CA",
      "email": "contact@excellentpizza.com",
      "phone": "+1-415-555-0123",
      "website": "https://excellentpizza.com",
      "rating": 4.8,
      "reviews_count": 523,
      "source": "google_maps",
      "scraped_at": "2024-01-15T10:30:00.000000"
    }
  ]
}
```

### JSONL Export

```jsonl
{"name": "Excellent Pizza", "location": "San Francisco, CA", ...}
{"name": "Pizza Palace", "location": "San Francisco, CA", ...}
```

## 💡 Examples

### Example 1: Basic Restaurant Search

```bash
map-scraper scrape \
  --location "Austin, TX" \
  --query "barbecue" \
  --output bbq_restaurants.csv
```

### Example 2: Advanced Search with Email Validation

```bash
map-scraper scrape \
  --location "Seattle, WA" \
  --query "coffee shops" \
  --business-type "Cafe" \
  --max-results 200 \
  --format json \
  --output coffee_shops.json \
  --validate-emails \
  --verbose
```

### Example 3: Multi-source Comparison

```bash
# Google Maps
map-scraper scrape --location "Boston, MA" --query "hotels" \
  --source google_maps --output boston_hotels_gm.csv

# OpenStreetMap
map-scraper scrape --location "Boston, MA" --query "hotels" \
  --source openstreetmap --output boston_hotels_osm.csv
```

### Example 4: Python Script

```python
from map_scraper import MapScraper, ScraperConfig, MapSource, Business
from map_scraper.export import DataExporter
from map_scraper.models import DataFormat
import json

# Configuration
config = ScraperConfig(
    location="Denver, CO",
    search_query="gyms",
    max_results=50,
    extract_emails=True,
    validate_emails=True,
)

# Scrape
scraper = MapScraper(config)
businesses = scraper.scrape()

# Filter results
high_rated = [b for b in businesses if b.rating and b.rating >= 4.5]

# Export
DataExporter.export(high_rated, "high_rated_gyms.json", DataFormat.JSON)

# Detailed processing
for business in high_rated:
    print(f"✓ {business.name}")
    print(f"  Rating: {business.rating}/5 ({business.reviews_count} reviews)")
    print(f"  Email: {business.email or 'N/A'}")
    print(f"  Phone: {business.phone or 'N/A'}")
    print()
```

## 🏗️ Architecture

### Project Structure

```
map-scraper/
├── map_scraper/
│   ├── __init__.py              # Package initialization
│   ├── cli.py                   # Command-line interface
│   ├── core.py                  # Core scraping logic
│   ├── models.py                # Data models
│   ├── export.py                # Export functionality
│   └── rate_limiter.py          # Rate limiting
├── tests/                       # Unit tests (future)
├── docs/                        # Documentation (future)
├── examples/                    # Example scripts
├── setup.py                     # Package setup
├── requirements.txt             # Python dependencies
├── LICENSE                      # MIT License
└── README.md                    # This file
```

### Components

- **CLI Module**: Command-line interface using Click framework
- **Core Module**: Main scraping logic with pluggable scrapers
- **Models**: Pydantic data models for type safety
- **Export**: Multi-format data export (CSV, JSON, JSONL)
- **Rate Limiter**: Token bucket rate limiting algorithm

### Design Patterns

- **Abstract Base Classes**: Extensible scraper interface
- **Factory Pattern**: Dynamic scraper creation
- **Strategy Pattern**: Multiple export formats
- **Data Validation**: Pydantic models for data integrity

## ⚙️ Rate Limiting & Ethics

### Rate Limiting

The tool includes built-in rate limiting to respect API quotas:

- Default: 30 requests per minute
- Configurable via `--rate-limit` flag
- Token bucket algorithm for smooth throttling

```bash
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --rate-limit 15  # 15 requests per minute
```

### Ethical Scraping

Please respect the terms of service and robots.txt:

1. **Check ToS**: Review the service's terms of service
2. **Robots.txt**: Respect robots.txt guidelines
3. **Rate Limiting**: Use appropriate rate limits
4. **User-Agent**: Identify your scraper properly
5. **Caching**: Avoid redundant requests
6. **Attribution**: Credit your data sources

### Legal Considerations

- Consult legal counsel about scraping in your jurisdiction
- Respect copyright and data privacy laws
- Follow GDPR and other data protection regulations
- Use data responsibly and ethically

## 🔧 Troubleshooting

### Common Issues

#### "No businesses found"

```bash
# Try with different search parameters
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --verbose  # Enable verbose logging for debugging
```

#### Rate limit errors

```bash
# Increase rate limit interval
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --rate-limit 10  # Decrease requests per minute
```

#### Timeout errors

```bash
# Increase timeout
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --timeout 60
```

### Enable Debug Logging

```bash
map-scraper scrape \
  --location "New York, NY" \
  --query "restaurants" \
  --verbose
```

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit changes**: `git commit -m 'Add amazing feature'`
4. **Push to branch**: `git push origin feature/amazing-feature`
5. **Submit a Pull Request**

### Development Setup

```bash
# Clone and install
git clone https://github.com/your-org/map-scraper.git
cd map-scraper
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black map_scraper/

# Type checking
mypy map_scraper/
```

### Areas for Contribution

- [ ] Additional map source support (Bing Maps, Apple Maps)
- [ ] Async/concurrent scraping
- [ ] Advanced email extraction
- [ ] Web UI for easier usage
- [ ] Database backend for storing results
- [ ] Machine learning for data validation
- [ ] Proxy support for large-scale scraping
- [ ] Integration with data enrichment APIs

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Click](https://click.palletsprojects.com/) for CLI
- Uses [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/) for parsing
- Inspired by community feedback and best practices

## 📞 Support

- **Issues**: Report bugs on [GitHub Issues](https://github.com/your-org/map-scraper/issues)
- **Discussions**: Join [GitHub Discussions](https://github.com/your-org/map-scraper/discussions)
- **Email**: support@example.com

## 🗺️ Roadmap

- [ ] v0.2.0: Async scraping support
- [ ] v0.3.0: Web UI dashboard
- [ ] v0.4.0: Database backend
- [ ] v0.5.0: AI-powered data enrichment
- [ ] v1.0.0: Production-ready release

---

**Made with ❤️ by the Map Scraper Community**
