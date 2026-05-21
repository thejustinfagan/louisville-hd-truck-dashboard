# Louisville HD Truck Morning Dashboard

Live daily intelligence platform for heavy-duty trucking & aftermarket.

**Status:** Phase 1 — Core Automation (in progress)

## Overview

Automated morning dashboard for HD trucking professionals in the Louisville-Lexington KY metro. Aggregates:

- Local fuel pricing (50mi radius around 40217)
- HD trucking & aftermarket news
- Key OEM/supplier equity signals
- Hyper-local transportation news
- Competitive distributor intelligence

## Goals (Phase 1)

- Replace manual Claude Artifact refreshes with automated daily runs
- Store history in SQLite
- Generate clean static HTML dashboard
- Support both scheduled (5:30 AM CDT) and on-demand refresh

## Tech Stack (Phase 1)

- Python 3.11+
- SQLite
- Jinja2 (HTML rendering)
- yfinance, requests, Playwright (scraping)
- APScheduler or cron

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_dashboard.py --refresh
```

## Next Steps

See `docs/ROADMAP.md` for phased implementation plan.

---

Built for Autocar Parts / Tuuk Tech. Ready to share via GitHub.