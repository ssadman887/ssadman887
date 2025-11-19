# Map Scraper - API Documentation

## Table of Contents

- [Core Classes](#core-classes)
- [Models](#models)
- [Export Classes](#export-classes)
- [Examples](#examples)
- [Error Handling](#error-handling)

## Core Classes

### MapScraper

Main orchestrator class for scraping operations.

```python
from map_scraper import MapScraper, ScraperConfig

scraper = MapScraper(config)
businesses = scraper.scrape()
```

#### Methods

##### `__init__(config: ScraperConfig) -> None`

Initialize the scraper with a configuration.

**Parameters:**
- `config`: ScraperConfig object with search parameters

**Example:**
```python
config = ScraperConfig(
    location="New York, NY",
    search_query="restaurants",
)
scraper = MapScraper(config)
```

##### `scrape() -> List[Business]`

Execute the scraping operation.

**Returns:**
- List of Business objects found

**Raises:**
- `ValueError`: If configuration is invalid
- `Exception`: For network or service errors

**Example:**
```python
try:
    businesses = scraper.scrape()
except Exception as e:
    print(f"Scraping failed: {e}")
```

#### Private Methods

##### `get_scraper() -> BaseMapScraper`

Get the appropriate scraper based on map source.

## Models

### ScraperConfig

Configuration dataclass for scraping parameters.

```python
from map_scraper.models import ScraperConfig, MapSource

config = ScraperConfig(
    location="New York, NY",
    search_query="restaurants",
)
```

#### Attributes

| Attribute | Type | Default | Description |
|-----------|------|---------|-------------|
| `location` | str | Required | Search location |
| `search_query` | str | Required | Business type to search |
| `business_type` | Optional[str] | None | Category filter |
| `radius_km` | int | 5 | Search radius in kilometers |
| `max_results` | int | 50 | Maximum results to return |
| `map_source` | MapSource | GOOGLE_MAPS | Data source |
| `timeout_seconds` | int | 30 | Request timeout |
| `rate_limit_requests_per_minute` | int | 30 | Rate limit |
| `retry_attempts` | int | 3 | Retry attempts |
| `retry_delay_seconds` | float | 1.0 | Delay between retries |
| `user_agent` | Optional[str] | None | Custom user-agent |
| `headless_browser` | bool | True | Use headless browser |
| `extract_emails` | bool | True | Extract emails |
| `extract_phone` | bool | True | Extract phone numbers |
| `extract_website` | bool | True | Extract websites |
| `deduplicate` | bool | True | Remove duplicates |
| `validate_emails` | bool | False | Validate email format |

#### Methods

##### `to_dict() -> Dict[str, Any]`

Convert configuration to dictionary.

```python
config_dict = config.to_dict()
```

### Business

Data model for business information.

```python
from map_scraper.models import Business

business = Business(
    name="Pizza Place",
    location="New York, NY",
    email="contact@pizza.com",
)
```

#### Attributes

| Attribute | Type | Default | Description |
|-----------|------|---------|-------------|
| `name` | str | Required | Business name |
| `location` | str | Required | Location |
| `latitude` | Optional[float] | None | Latitude coordinate |
| `longitude` | Optional[float] | None | Longitude coordinate |
| `email` | Optional[str] | None | Business email |
| `phone` | Optional[str] | None | Phone number |
| `website` | Optional[str] | None | Website URL |
| `category` | Optional[str] | None | Business category |
| `rating` | Optional[float] | None | Rating (0-5) |
| `reviews_count` | Optional[int] | None | Number of reviews |
| `address` | Optional[str] | None | Full address |
| `city` | Optional[str] | None | City |
| `country` | Optional[str] | None | Country |
| `source` | str | "unknown" | Data source |
| `scraped_at` | str | UTC now | Scrape timestamp |
| `extra_data` | Dict | {} | Additional data |

#### Methods

##### `to_dict() -> Dict[str, Any]`

Convert to dictionary for export.

```python
data = business.to_dict()
print(data["email"])
```

##### `__eq__(other: Business) -> bool`

Check equality for deduplication.

```python
b1 = Business(name="Pizza", location="NYC")
b2 = Business(name="Pizza", location="NYC")
assert b1 == b2
```

##### `__hash__() -> int`

Make hashable for set operations.

```python
businesses = {b1, b2, b3}  # Automatic deduplication
```

### Enums

#### MapSource

```python
from map_scraper.models import MapSource

source = MapSource.GOOGLE_MAPS  # "google_maps"
source = MapSource.OPENSTREETMAP  # "openstreetmap"
source = MapSource.BING_MAPS  # "bing_maps"
```

#### DataFormat

```python
from map_scraper.models import DataFormat

format = DataFormat.CSV  # "csv"
format = DataFormat.JSON  # "json"
format = DataFormat.JSONL  # "jsonl"
```

## Export Classes

### DataExporter

Static methods for exporting business data.

```python
from map_scraper.export import DataExporter
from map_scraper.models import DataFormat

businesses = [...]  # List of Business objects
DataExporter.export(businesses, "output.csv", DataFormat.CSV)
```

#### Static Methods

##### `export(businesses: List[Business], output_path: str, format: DataFormat) -> str`

Export businesses to file.

**Parameters:**
- `businesses`: List of Business objects
- `output_path`: File path for export
- `format`: Export format (CSV, JSON, JSONL)

**Returns:**
- Path to exported file

**Raises:**
- `ValueError`: If format is unsupported

**Example:**
```python
output_file = DataExporter.export(
    businesses,
    "results.csv",
    DataFormat.CSV
)
print(f"Exported to: {output_file}")
```

## RateLimiter

Token bucket rate limiter.

```python
from map_scraper.rate_limiter import RateLimiter

limiter = RateLimiter(requests_per_minute=30)
wait_time = limiter.get_wait_time()
limiter.record_request()
```

### Methods

#### `__init__(requests_per_minute: int)`

Initialize rate limiter.

#### `record_request() -> None`

Record a request timestamp.

#### `get_wait_time() -> float`

Get time to wait before next request (in seconds).

#### `reset() -> None`

Reset the rate limiter.

## Examples

### Basic Scraping

```python
from map_scraper import MapScraper, ScraperConfig, MapSource

config = ScraperConfig(
    location="New York, NY",
    search_query="restaurants",
    max_results=10,
)

scraper = MapScraper(config)
businesses = scraper.scrape()

for business in businesses:
    print(f"{business.name} - {business.rating}/5")
```

### Export Multiple Formats

```python
from map_scraper import MapScraper, ScraperConfig
from map_scraper.export import DataExporter
from map_scraper.models import DataFormat

config = ScraperConfig(
    location="Austin, TX",
    search_query="coffee",
)

scraper = MapScraper(config)
businesses = scraper.scrape()

# Export to all formats
DataExporter.export(businesses, "coffee.csv", DataFormat.CSV)
DataExporter.export(businesses, "coffee.json", DataFormat.JSON)
DataExporter.export(businesses, "coffee.jsonl", DataFormat.JSONL)
```

### Filtering and Processing

```python
from map_scraper import MapScraper, ScraperConfig

config = ScraperConfig(
    location="San Francisco, CA",
    search_query="restaurants",
    extract_emails=True,
    validate_emails=True,
)

scraper = MapScraper(config)
businesses = scraper.scrape()

# Filter high-rated with email
premium = [
    b for b in businesses 
    if b.rating and b.rating >= 4.5 and b.email
]

print(f"Premium businesses: {len(premium)}")
for business in premium:
    print(f"✓ {business.name} ({business.rating}★)")
    print(f"  {business.email}")
```

### Error Handling

```python
from map_scraper import MapScraper, ScraperConfig
import logging

logging.basicConfig(level=logging.ERROR)

try:
    config = ScraperConfig(
        location="New York, NY",
        search_query="restaurants",
    )
    scraper = MapScraper(config)
    businesses = scraper.scrape()
except ValueError as e:
    print(f"Configuration error: {e}")
except Exception as e:
    print(f"Scraping error: {e}")
```

## Error Handling

### Common Exceptions

#### ValueError

Raised when configuration is invalid:

```python
try:
    config = ScraperConfig(
        location="",  # Empty location
        search_query="restaurants",
    )
except ValueError as e:
    print(f"Invalid config: {e}")
```

#### Exception

General exceptions for network or service errors:

```python
try:
    businesses = scraper.scrape()
except Exception as e:
    print(f"Error: {e}")
    # Handle retry logic
```

### Best Practices

1. **Always handle exceptions** when scraping
2. **Use try-except blocks** for API calls
3. **Log errors** for debugging
4. **Implement retry logic** for temporary failures
5. **Check rate limits** before making requests

## Type Hints

Full type hints are provided for IDE support:

```python
from typing import List
from map_scraper import MapScraper, ScraperConfig
from map_scraper.models import Business

def process_businesses(
    config: ScraperConfig
) -> List[Business]:
    scraper = MapScraper(config)
    return scraper.scrape()
```

---

For more details, see [README.md](README.md)
