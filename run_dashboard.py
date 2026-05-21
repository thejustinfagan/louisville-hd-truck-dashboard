#!/usr/bin/env python3
"""
Louisville HD Truck Morning Dashboard - Main Runner
Phase 1: Core Automation
"""
import argparse
import logging
from datetime import datetime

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
        # TODO: Call scrapers in sequence
        # 1. Fuel (AAA metro → state → EIA)
        # 2. Markets (yfinance)
        # 3. News (HD + Aftermarket + Local)
        # 4. Competitors
        # 5. Render Jinja2 dashboard
        logger.info("Refresh logic not yet implemented (Phase 1 scaffold)")
    else:
        logger.info("No action specified. Use --refresh to run.")

    logger.info("Run complete.")


if __name__ == "__main__":
    main()