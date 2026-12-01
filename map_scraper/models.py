"""Data models for map scraper."""

from typing import Optional, List, Dict, Any
from dataclasses import dataclass, asdict, field
from enum import Enum
from datetime import datetime, timezone


class MapSource(str, Enum):
    """Supported map sources."""
    GOOGLE_MAPS = "google_maps"
    OPENSTREETMAP = "openstreetmap"
    BING_MAPS = "bing_maps"


class DataFormat(str, Enum):
    """Supported export formats."""
    CSV = "csv"
    JSON = "json"
    JSONL = "jsonl"


@dataclass
class Business:
    """Business information extracted from maps."""
    name: str
    location: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    category: Optional[str] = None
    rating: Optional[float] = None
    reviews_count: Optional[int] = None
    address: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    source: str = "unknown"
    scraped_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    extra_data: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)

    def __hash__(self) -> int:
        """Make hashable for deduplication."""
        return hash((self.name, self.location, self.email))

    def __eq__(self, other) -> bool:
        """Check equality for deduplication."""
        if not isinstance(other, Business):
            return False
        return (
            self.name.lower().strip() == other.name.lower().strip() and
            self.location.lower().strip() == other.location.lower().strip()
        )


@dataclass
class ScraperConfig:
    """Configuration for map scraper."""
    location: str
    search_query: str
    business_type: Optional[str] = None
    radius_km: int = 5
    max_results: int = 50
    map_source: MapSource = MapSource.GOOGLE_MAPS
    timeout_seconds: int = 30
    rate_limit_requests_per_minute: int = 30
    retry_attempts: int = 3
    retry_delay_seconds: float = 1.0
    user_agent: Optional[str] = None
    headless_browser: bool = True
    extract_emails: bool = True
    extract_phone: bool = True
    extract_website: bool = True
    deduplicate: bool = True
    validate_emails: bool = False

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        data = asdict(self)
        data['map_source'] = self.map_source.value
        return data
