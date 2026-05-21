#!/usr/bin/env python3
"""
Louisville HD Truck Morning Dashboard - Main Runner
Phase 1: Core Automation
"""
import argparse
import logging
from datetime import datetime

from scrapers.fuel import fetch_fuel_price
from render.dashboard import render_dashboard

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Louisville HD Truck Dashboard")
    parser.add_argument("--refresh", action="store_true", help="Force full refresh")
    parser.add_argument("--city", default="louisville", help="City slug to refresh")
    args = parser.parse_args()

    logger.info("=== Louisville HD Truck Morning Dashboard ===")
    logger.info(f"Run started at {datetime.now().isoformat()}")

    if args.refresh:
        logger.info("Full refresh requested")

        # 1. Fuel (placeholder for now)
        fuel_data = fetch_fuel_price()

        # 2. Render dashboard
        dashboard_data = {
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M %Z"),
            "fuel": fuel_data,
        }
        render_dashboard(dashboard_data)

        logger.info("Refresh complete. Open output/dashboard.html")
    else:
        logger.info("No action specified. Use --refresh to run.")

    logger.info("Run complete.")


if __name__ == "__main__":
    main()