"""Tests for data models."""

from map_scraper.models import Business, ScraperConfig, MapSource, DataFormat


def test_business_creation():
    """Test Business model creation."""
    business = Business(
        name="Test Business",
        location="Test City",
        email="test@example.com",
        phone="+1-555-0123",
        rating=4.5,
    )
    
    assert business.name == "Test Business"
    assert business.location == "Test City"
    assert business.email == "test@example.com"
    assert business.rating == 4.5


def test_business_to_dict():
    """Test Business to_dict conversion."""
    business = Business(
        name="Test Business",
        location="Test City",
        email="test@example.com",
    )
    
    data = business.to_dict()
    assert isinstance(data, dict)
    assert data["name"] == "Test Business"
    assert data["email"] == "test@example.com"


def test_business_deduplication():
    """Test Business deduplication."""
    b1 = Business(name="Pizza Place", location="New York")
    b2 = Business(name="Pizza Place", location="New York")
    b3 = Business(name="Burger Place", location="New York")
    
    assert b1 == b2
    assert b1 != b3


def test_scraper_config_creation():
    """Test ScraperConfig creation."""
    config = ScraperConfig(
        location="Test City",
        search_query="restaurants",
        business_type="Italian",
        max_results=50,
    )
    
    assert config.location == "Test City"
    assert config.search_query == "restaurants"
    assert config.max_results == 50


def test_scraper_config_defaults():
    """Test ScraperConfig default values."""
    config = ScraperConfig(
        location="Test City",
        search_query="restaurants",
    )
    
    assert config.radius_km == 5
    assert config.max_results == 50
    assert config.map_source == MapSource.GOOGLE_MAPS
    assert config.rate_limit_requests_per_minute == 30
    assert config.extract_emails is True
    assert config.deduplicate is True


def test_map_source_enum():
    """Test MapSource enum."""
    assert MapSource.GOOGLE_MAPS.value == "google_maps"
    assert MapSource.OPENSTREETMAP.value == "openstreetmap"
    assert MapSource.BING_MAPS.value == "bing_maps"


def test_data_format_enum():
    """Test DataFormat enum."""
    assert DataFormat.CSV.value == "csv"
    assert DataFormat.JSON.value == "json"
    assert DataFormat.JSONL.value == "jsonl"
