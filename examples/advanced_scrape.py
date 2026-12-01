#!/usr/bin/env python3
"""Advanced example of using map scraper with filtering and processing."""

from map_scraper import MapScraper, ScraperConfig, MapSource
from map_scraper.export import DataExporter
from map_scraper.models import DataFormat


def main():
    """Run advanced scraping example."""
    
    locations = [
        ("San Francisco, CA", "coffee"),
        ("Austin, TX", "BBQ"),
        ("Portland, OR", "Vegan"),
    ]
    
    all_businesses = []
    
    for location, query in locations:
        print(f"\nSearching for {query} in {location}...")
        
        config = ScraperConfig(
            location=location,
            search_query=query,
            map_source=MapSource.GOOGLE_MAPS,
            max_results=20,
            extract_emails=True,
            validate_emails=True,
            deduplicate=True,
        )
        
        scraper = MapScraper(config)
        businesses = scraper.scrape()
        all_businesses.extend(businesses)
        
        print(f"Found {len(businesses)} businesses")
    
    # Filter high-rated businesses
    high_rated = [b for b in all_businesses if b.rating and b.rating >= 4.5]
    
    # Filter businesses with email
    with_email = [b for b in high_rated if b.email]
    
    print(f"\n=== Summary ===")
    print(f"Total businesses: {len(all_businesses)}")
    print(f"High-rated (4.5+): {len(high_rated)}")
    print(f"With email: {len(with_email)}")
    
    # Export filtered results
    if with_email:
        print(f"\nExporting {len(with_email)} high-rated businesses with emails...")
        DataExporter.export(
            with_email,
            "premium_businesses.json",
            DataFormat.JSON
        )
        print("Exported to: premium_businesses.json")


if __name__ == "__main__":
    main()
