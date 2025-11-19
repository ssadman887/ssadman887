"""Rate limiting functionality."""

import time
from collections import deque
from typing import Deque
from datetime import datetime, timedelta
import logging


logger = logging.getLogger(__name__)


class RateLimiter:
    """Token bucket rate limiter."""

    def __init__(self, requests_per_minute: int = 30):
        """
        Initialize rate limiter.

        Args:
            requests_per_minute: Maximum requests per minute.
        """
        self.requests_per_minute = requests_per_minute
        self.requests_per_second = requests_per_minute / 60.0
        self.request_times: Deque[float] = deque(maxlen=requests_per_minute)

    def record_request(self):
        """Record a request timestamp."""
        self.request_times.append(time.time())

    def get_wait_time(self) -> float:
        """
        Calculate wait time before next request.

        Returns:
            Wait time in seconds.
        """
        if len(self.request_times) < self.requests_per_minute:
            return 0.0

        # Check time window
        time_window = 60.0  # 1 minute
        oldest_request = min(self.request_times)
        current_time = time.time()
        time_since_oldest = current_time - oldest_request

        if time_since_oldest < time_window:
            # Need to wait
            wait_time = time_window - time_since_oldest + 0.1  # Add small buffer
            return wait_time

        return 0.0

    def reset(self):
        """Reset the rate limiter."""
        self.request_times.clear()
