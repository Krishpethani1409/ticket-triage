# AI Support Ticket Triage

Automated pipeline that classifies support tickets, sets priority, drafts replies and writes a report. It runs daily on GitHub Actions.

`tickets.csv -> classify (Claude, with rule-based fallback) -> validate -> triaged.csv + report.md`

## Run
    pip install -r requirements.txt
    python triage.py        # works offline using rules
    pytest -q

For AI mode, set `ANTHROPIC_API_KEY` (locally, or as a GitHub Actions secret). API usage is billed.

## Design points
- Model output is validated against a fixed schema
- Falls back to rules if the API call fails
- Ticket text is treated as data, to reduce prompt injection risk
- CSV output is protected against formula injection
- Replies are drafts for human review; nothing is sent

## Limitations and next steps
- Sample data is synthetic; input is a static CSV
- The rule baseline is simple keyword matching
- Next: read from email or a helpdesk API, measure accuracy on labelled tickets
