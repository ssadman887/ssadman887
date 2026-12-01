#!/usr/bin/env python3
"""Basic example of using map scraper."""

from map_scraper import MapScraper, ScraperConfig, MapSource
from map_scraper.export import DataExporter
from map_scraper.models import DataFormat


def main():
    """Run basic scraping example."""
    
    # Create configuration
    config = ScraperConfig(
        location="New York, NY",
        search_query="restaurants",
        business_type="Italian",
        map_source=MapSource.GOOGLE_MAPS,
        max_results=10,
        extract_emails=True,
        extract_phone=True,
    )
    
    # Execute scrape
    print("Starting scrape...")
    scraper = MapScraper(config)
    businesses = scraper.scrape()
    
    # Display results
    print(f"\nFound {len(businesses)} businesses:\n")
    for i, business in enumerate(businesses, 1):
        print(f"{i}. {business.name}")
        print(f"   Location: {business.location}")
        print(f"   Email: {business.email or 'N/A'}")
        print(f"   Phone: {business.phone or 'N/A'}")
        if business.rating:
            print(f"   Rating: {business.rating}/5")
        print()
    
    # Export to CSV
    print("Exporting results...")
    csv_path = DataExporter.export(
        businesses,
        "restaurants_ny.csv",
        DataFormat.CSV
    )
    print(f"Exported to: {csv_path}")
    
    # Export to JSON
    json_path = DataExporter.export(
        businesses,
        "restaurants_ny.json",
        DataFormat.JSON
    )
    print(f"Exported to: {json_path}")


if __name__ == "__main__":
    main()
