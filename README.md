# Lead Scoring Web Agent

This project demonstrates a lead identification, enrichment, and scoring system
for prioritizing high-intent biotech and life-science prospects.

## What it does
- Loads lead data from CSV
- Applies rule-based propensity scoring (0–100)
- Ranks leads automatically
- Provides searchable, downloadable dashboard via Streamlit

## Tech Stack
- Python
- Pandas
- Streamlit

## How to run locally
pip install -r requirements.txt
streamlit run app.py

## Notes
This is a demo using static data to illustrate methodology.
In production, data sources would include LinkedIn, PubMed, and funding APIs.
