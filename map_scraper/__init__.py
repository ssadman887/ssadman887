"""Map Scraper - Extract business and contact information from map services."""

__version__ = "0.1.0"
__author__ = "Map Scraper Contributors"
__license__ = "MIT"

from map_scraper.core import MapScraper
from map_scraper.models import Business, ScraperConfig

__all__ = ["MapScraper", "Business", "ScraperConfig", "__version__"]
