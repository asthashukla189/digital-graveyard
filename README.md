# Digital Graveyard — Tech Product Autopsy

An analysis of 299 products killed by Google, uncovering patterns 
in how and why tech products die.

## Dashboard Preview
![Dashboard](dashboard_preview.png)

## Key Questions Explored
- Which year was Google's most deadly for its own products?
- What type of product dies the fastest — apps, services or hardware?
- Which products had the shortest lifespan before being killed?
- Is Google's kill rate accelerating over time?

## Key Findings
- 2019 was Google's deadliest year with 37 products killed
- Apps have the shortest average lifespan at 4.1 years
- 71% of all killed products were services
- Some products were killed in under 3 months of launch

## Tech Stack
- Python (pandas, requests) — data fetching and cleaning
- SQLite — structured analysis and insight extraction
- Power BI — interactive dashboard

## Project Structure
```
digital-graveyard/
├── clean_data.py          # fetches and cleans raw data from killedbygoogle.com
├── analyse.py             # SQL queries and insight extraction
├── digital_graveyard_clean.csv   # cleaned dataset
├── kills_per_year.csv     # aggregated kills by year
├── kills_by_category.csv  # aggregated kills by product type
├── lifespan_by_category.csv      # average lifespan by category
└── dashboard.pbix         # Power BI dashboard file
```

## Data Source
Live data from [killedbygoogle.com](https://killedbygoogle.com) via their 
official GitHub repository.