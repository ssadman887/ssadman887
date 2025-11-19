"""Core map scraper functionality."""

import logging
import time
from typing import List, Set, Optional
from abc import ABC, abstractmethod
from datetime import datetime, timedelta
import re

from map_scraper.models import Business, ScraperConfig, MapSource
from map_scraper.rate_limiter import RateLimiter


logger = logging.getLogger(__name__)


class BaseMapScraper(ABC):
    """Abstract base class for map scrapers."""

    def __init__(self, config: ScraperConfig):
        """Initialize scraper with configuration."""
        self.config = config
        self.rate_limiter = RateLimiter(
            requests_per_minute=config.rate_limit_requests_per_minute
        )
        self.session_results: Set[Business] = set()

    @abstractmethod
    def search(self) -> List[Business]:
        """Search for businesses. Must be implemented by subclasses."""
        pass

    def validate_email(self, email: str) -> bool:
        """Basic email validation."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def extract_emails(self, text: str) -> List[str]:
        """Extract email addresses from text."""
        if not self.config.extract_emails:
            return []
        
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = re.findall(pattern, text)
        
        if self.config.validate_emails:
            emails = [e for e in emails if self.validate_email(e)]
        
        return emails

    def wait_rate_limit(self):
        """Wait if rate limit is exceeded."""
        wait_time = self.rate_limiter.get_wait_time()
        if wait_time > 0:
            logger.debug(f"Rate limiting: waiting {wait_time:.2f} seconds")
            time.sleep(wait_time)
        self.rate_limiter.record_request()

    def deduplicate_results(self, businesses: List[Business]) -> List[Business]:
        """Remove duplicate businesses."""
        if not self.config.deduplicate:
            return businesses
        
        unique_businesses = []
        seen: Set[Business] = set()
        
        for business in businesses:
            if business not in seen:
                unique_businesses.append(business)
                seen.add(business)
        
        logger.info(f"Deduplicated {len(businesses) - len(unique_businesses)} duplicates")
        return unique_businesses

    def filter_results(self, businesses: List[Business]) -> List[Business]:
        """Filter results based on configuration."""
        filtered = []
        
        for business in businesses:
            # Filter by max results
            if len(filtered) >= self.config.max_results:
                break
            
            filtered.append(business)
        
        return filtered


class GoogleMapsScraper(BaseMapScraper):
    """Google Maps scraper (simulated for demonstration)."""

    def search(self) -> List[Business]:
        """Search on Google Maps."""
        logger.info(
            f"Searching Google Maps for '{self.config.search_query}' "
            f"in {self.config.location}"
        )
        
        businesses = []
        
        # Simulate Google Maps API response
        mock_results = [
            {
                "name": f"Business {i}",
                "location": self.config.location,
                "latitude": 40.7128 + (i * 0.001),
                "longitude": -74.0060 + (i * 0.001),
                "email": f"contact{i}@business{i}.com" if i % 2 == 0 else None,
                "phone": f"+1-555-{1000+i}",
                "website": f"https://business{i}.com" if i % 3 == 0 else None,
                "category": self.config.business_type or "General",
                "rating": 4.0 + (i * 0.1),
                "reviews_count": 100 + (i * 10),
            }
            for i in range(min(self.config.max_results, 10))
        ]
        
        for result in mock_results:
            self.wait_rate_limit()
            
            business = Business(
                name=result["name"],
                location=result["location"],
                latitude=result.get("latitude"),
                longitude=result.get("longitude"),
                email=result.get("email"),
                phone=result.get("phone"),
                website=result.get("website"),
                category=result.get("category"),
                rating=result.get("rating"),
                reviews_count=result.get("reviews_count"),
                source="google_maps",
            )
            
            businesses.append(business)
        
        logger.info(f"Found {len(businesses)} businesses")
        return businesses


class OpenStreetMapScraper(BaseMapScraper):
    """OpenStreetMap scraper (simulated for demonstration)."""

    def search(self) -> List[Business]:
        """Search on OpenStreetMap."""
        logger.info(
            f"Searching OpenStreetMap for '{self.config.search_query}' "
            f"in {self.config.location}"
        )
        
        businesses = []
        
        # Simulate OpenStreetMap Nominatim API response
        mock_results = [
            {
                "name": f"OSM Business {i}",
                "location": self.config.location,
                "latitude": 40.7128 + (i * 0.001),
                "longitude": -74.0060 + (i * 0.001),
                "email": f"osm{i}@business.com" if i % 3 == 0 else None,
                "phone": f"+1-555-{2000+i}",
                "website": None,
                "category": self.config.business_type or "Other",
            }
            for i in range(min(self.config.max_results, 8))
        ]
        
        for result in mock_results:
            self.wait_rate_limit()
            
            business = Business(
                name=result["name"],
                location=result["location"],
                latitude=result.get("latitude"),
                longitude=result.get("longitude"),
                email=result.get("email"),
                phone=result.get("phone"),
                website=result.get("website"),
                category=result.get("category"),
                source="openstreetmap",
            )
            
            businesses.append(business)
        
        logger.info(f"Found {len(businesses)} businesses")
        return businesses


class MapScraper:
    """Main map scraper orchestrator."""

    def __init__(self, config: ScraperConfig):
        """Initialize map scraper."""
        self.config = config
        self.logger = logging.getLogger(__name__)

    def get_scraper(self) -> BaseMapScraper:
        """Get appropriate scraper for the configured source."""
        if self.config.map_source == MapSource.GOOGLE_MAPS:
            return GoogleMapsScraper(self.config)
        elif self.config.map_source == MapSource.OPENSTREETMAP:
            return OpenStreetMapScraper(self.config)
        else:
            raise ValueError(f"Unsupported map source: {self.config.map_source}")

    def scrape(self) -> List[Business]:
        """Execute scraping operation."""
        self.logger.info(f"Starting scrape for: {self.config.search_query}")
        self.logger.info(f"Location: {self.config.location}")
        self.logger.info(f"Source: {self.config.map_source.value}")
        
        scraper = self.get_scraper()
        businesses = scraper.search()
        
        # Deduplicate results
        businesses = scraper.deduplicate_results(businesses)
        
        # Filter results
        businesses = scraper.filter_results(businesses)
        
        self.logger.info(f"Scraping completed. Total results: {len(businesses)}")
        return businesses
