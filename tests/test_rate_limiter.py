"""Tests for rate limiter."""

import time
from map_scraper.rate_limiter import RateLimiter


def test_rate_limiter_creation():
    """Test RateLimiter creation."""
    limiter = RateLimiter(requests_per_minute=30)
    assert limiter.requests_per_minute == 30


def test_rate_limiter_no_wait_initially():
    """Test that no wait is needed initially."""
    limiter = RateLimiter(requests_per_minute=30)
    wait_time = limiter.get_wait_time()
    assert wait_time == 0.0


def test_rate_limiter_record_request():
    """Test recording requests."""
    limiter = RateLimiter(requests_per_minute=3)
    
    # Record requests
    limiter.record_request()
    limiter.record_request()
    limiter.record_request()
    
    assert len(limiter.request_times) == 3


def test_rate_limiter_reset():
    """Test rate limiter reset."""
    limiter = RateLimiter(requests_per_minute=30)
    limiter.record_request()
    limiter.record_request()
    
    assert len(limiter.request_times) > 0
    
    limiter.reset()
    assert len(limiter.request_times) == 0
