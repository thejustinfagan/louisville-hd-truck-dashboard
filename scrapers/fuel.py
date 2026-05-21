"""
Fuel Price Scraper for Louisville HD Truck Dashboard
Priority: AAA metro (40217 50mi) → KY state → EIA regional fallback
"""
import logging
from typing import Optional, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)


def fetch_fuel_price(zip_code: str = "40217", radius: int = 50) -> Dict[str, Any]:
    """
    Fetch current diesel price for the given metro area.
    Returns structured data with source and fallback info.
    """
    logger.info(f"Fetching fuel price for {zip_code} ({radius}mi radius)")

    # TODO: Implement real scraping
    # 1. Try AAA metro page first (https://gasprices.aaa.com/local-fuel-prices/)
    # 2. Fall back to state-level
    # 3. Final fallback to EIA

    result = {
        "current_price": 3.45,  # placeholder
        "source": "placeholder",
        "metro_level": False,
        "yoy_change": "+0.52",
        "yoy_percent": "+17.8%",
        "updated_at": datetime.utcnow().isoformat(),
        "fallback_used": True,
    }

    logger.info(f"Fuel data fetched (placeholder): ${result['current_price']}")
    return result


def get_fuel_history(days: int = 1825) -> list:
    """Return historical monthly diesel averages for sparkline (EIA data)."""
    # TODO: Pull from EIA or stored data
    return []