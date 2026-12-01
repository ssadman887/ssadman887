"""Command-line interface for map scraper."""

import logging
import sys
from pathlib import Path
from typing import Optional

import click
from dotenv import load_dotenv

from map_scraper.core import MapScraper
from map_scraper.models import ScraperConfig, MapSource, DataFormat
from map_scraper.export import DataExporter


# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@click.group()
@click.version_option(version="0.1.0", prog_name="map-scraper")
def main():
    """Map Scraper - Extract business and contact information from map services."""
    pass


@main.command()
@click.option(
    '--location',
    required=True,
    help='Search location (e.g., "New York, NY" or coordinates)'
)
@click.option(
    '--query',
    required=True,
    help='Search query (e.g., "restaurants", "plumbers")'
)
@click.option(
    '--source',
    type=click.Choice(['google_maps', 'openstreetmap', 'bing_maps'], case_sensitive=False),
    default='google_maps',
    help='Map source to scrape'
)
@click.option(
    '--business-type',
    default=None,
    help='Specific business type/category to filter'
)
@click.option(
    '--radius',
    type=int,
    default=5,
    help='Search radius in kilometers'
)
@click.option(
    '--max-results',
    type=int,
    default=50,
    help='Maximum number of results to retrieve'
)
@click.option(
    '--output',
    type=click.Path(),
    default='output.csv',
    help='Output file path'
)
@click.option(
    '--format',
    type=click.Choice(['csv', 'json', 'jsonl'], case_sensitive=False),
    default='csv',
    help='Export format'
)
@click.option(
    '--timeout',
    type=int,
    default=30,
    help='Request timeout in seconds'
)
@click.option(
    '--rate-limit',
    type=int,
    default=30,
    help='Maximum requests per minute'
)
@click.option(
    '--retry-attempts',
    type=int,
    default=3,
    help='Number of retry attempts'
)
@click.option(
    '--no-emails',
    is_flag=True,
    help='Skip email extraction'
)
@click.option(
    '--no-phone',
    is_flag=True,
    help='Skip phone number extraction'
)
@click.option(
    '--no-website',
    is_flag=True,
    help='Skip website extraction'
)
@click.option(
    '--no-dedup',
    is_flag=True,
    help='Skip deduplication'
)
@click.option(
    '--validate-emails',
    is_flag=True,
    help='Validate email addresses'
)
@click.option(
    '--headless',
    is_flag=True,
    default=True,
    help='Use headless browser mode'
)
@click.option(
    '--verbose',
    '-v',
    is_flag=True,
    help='Enable verbose logging'
)
def scrape(
    location: str,
    query: str,
    source: str,
    business_type: Optional[str],
    radius: int,
    max_results: int,
    output: str,
    format: str,
    timeout: int,
    rate_limit: int,
    retry_attempts: int,
    no_emails: bool,
    no_phone: bool,
    no_website: bool,
    no_dedup: bool,
    validate_emails: bool,
    headless: bool,
    verbose: bool,
):
    """Scrape business information from map services."""
    
    if verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        # Validate and convert inputs
        map_source = MapSource(source)
        export_format = DataFormat(format)
        
        # Create configuration
        config = ScraperConfig(
            location=location,
            search_query=query,
            business_type=business_type,
            radius_km=radius,
            max_results=max_results,
            map_source=map_source,
            timeout_seconds=timeout,
            rate_limit_requests_per_minute=rate_limit,
            retry_attempts=retry_attempts,
            extract_emails=not no_emails,
            extract_phone=not no_phone,
            extract_website=not no_website,
            deduplicate=not no_dedup,
            validate_emails=validate_emails,
            headless_browser=headless,
        )
        
        logger.info("Starting map scraper...")
        logger.info(f"Configuration: {config.to_dict()}")
        
        # Execute scrape
        scraper = MapScraper(config)
        businesses = scraper.scrape()
        
        if not businesses:
            click.echo("No businesses found.", err=True)
            return
        
        # Export results
        click.echo(f"\nFound {len(businesses)} businesses. Exporting to {output}...")
        output_file = DataExporter.export(businesses, output, export_format)
        
        click.echo(f"✓ Successfully exported to: {output_file}")
        click.echo(f"  Format: {export_format.value.upper()}")
        click.echo(f"  Results: {len(businesses)}")
        
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        logger.error(f"Scraping failed: {e}", exc_info=verbose)
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
@click.option(
    '--config-path',
    type=click.Path(exists=True),
    help='Path to configuration file'
)
@click.option(
    '--output',
    type=click.Path(),
    default='config-template.yaml',
    help='Output path for config template'
)
def config(config_path: Optional[str], output: str):
    """Generate or display configuration template."""
    
    template = """# Map Scraper Configuration Template
# Copy and modify this file to use custom settings

scraper:
  # Map source: google_maps, openstreetmap, bing_maps
  source: google_maps
  
  # Search parameters
  location: "New York, NY"
  search_query: "restaurants"
  business_type: "Italian restaurant"
  radius_km: 5
  max_results: 50
  
  # Request settings
  timeout_seconds: 30
  rate_limit_requests_per_minute: 30
  retry_attempts: 3
  
  # Data extraction
  extract_emails: true
  extract_phone: true
  extract_website: true
  validate_emails: false
  
  # Processing
  deduplicate: true
  headless_browser: true

export:
  # Output format: csv, json, jsonl
  format: csv
  output_path: "businesses.csv"

logging:
  # Log level: DEBUG, INFO, WARNING, ERROR, CRITICAL
  level: INFO
  file: "map_scraper.log"
"""
    
    if config_path:
        click.echo(f"Reading config from: {config_path}")
        with open(config_path, 'r') as f:
            click.echo(f.read())
    else:
        output_path = Path(output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            f.write(template)
        
        click.echo(f"Config template generated: {output}")


@main.command()
def version():
    """Show version information."""
    click.echo("map-scraper version 0.1.0")
    click.echo("License: MIT")
    click.echo("Repository: https://github.com/your-org/map-scraper")


if __name__ == '__main__':
    main()
