# US Companies Using OpenAI Without Lever 2026

Structured zero PII sample of United States software companies disclosing OpenAI without Lever on official legal subprocessor pages, enriched with Domain Authority, hosting platform, hiring signals, and source URLs.

This repository includes a zero dependency Python CLI (`cli.py`) and a **50 row CC BY 4.0 sample** (`sample.csv`) drawn from the full **1,469 row** live SpecStream dataset.

## Full Dataset and Live API

* **Download the complete CSV (1,469 rows, $15 to $99 instant download or $49/month Monthly Pro Pass for 5,000 rows/month):** https://specstream.ai/data/subprocessor-hypermatrix-lists/using-openai-without-lever-in-us
* **Browse all slices in this family:** https://specstream.ai/data/subprocessor-hypermatrix-lists
* **Live Web Data API and MCP Server ($2 free credit, no card required):** https://specstream.ai/app

## Quick Start

```bash
python3 cli.py --limit 5
python3 cli.py --search "stripe" --json
SPECSTREAM_API_KEY=your_key python3 cli.py --live-query "enterprise SaaS subprocessors 2026" --limit 5
```

## Schema

| Column | Description |
| --- | --- |
| `company_name` | Verified field from SpecStream |
| `domain` | Verified field from SpecStream |
| `stack_description` | Verified field from SpecStream |
| `domain_authority` | Verified field from SpecStream |
| `country` | Verified field from SpecStream |
| `server_platform` | Verified field from SpecStream |
| `hiring_status` | Verified field from SpecStream |
| `source` | Verified field from SpecStream |

## License

MIT License. Sample data released under CC BY 4.0 by SpecStream (`https://specstream.ai`).
