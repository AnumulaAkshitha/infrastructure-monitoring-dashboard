# Infrastructure Monitoring Dashboard 📊

A real-time infrastructure monitoring pipeline with automated 
alerting and KPI report generation — simulating Prometheus/Grafana 
style DevOps observability workflows.

## What it does
Instead of manually checking servers, this pipeline:
- Automatically fetches metrics from multiple servers
- Checks thresholds and fires alerts if something is wrong
- Generates a CSV report ready for Power BI / Tableau dashboard

## Pipeline Stages
| Stage | What it does |
|-------|-------------|
| 📡 Fetch Metrics | Collects CPU, memory, uptime, requests/sec from servers |
| 🚨 Alert Check | Fires alerts if CPU > 70%, Memory > 75%, Uptime < 99% |
| 📊 KPI Report | Auto-generates timestamped CSV report for dashboard |

## Alert Thresholds
| Metric | Threshold | Severity |
|--------|-----------|----------|
| CPU Usage | > 70% | ⚠️ Warning |
| Memory Usage | > 75% | ⚠️ Warning |
| Server Uptime | < 99% | 🔴 Critical |

## How to Run
```bash
python data_pipeline.py
```

## Expected Output
⚙️  MONITORING PIPELINE STARTED
📡 FETCHING SYSTEM METRICS...
✅ Fetched metrics from 3 servers
🚨 CHECKING ALERT THRESHOLDS...
⚠️  HIGH CPU on prod-server-01: 72%
⚠️  HIGH MEMORY on prod-server-02: 80%
🔴 LOW UPTIME on prod-server-02: 98.7%
📊 GENERATING KPI REPORT...
📈 Avg CPU Usage    : 49.0%
💾 Avg Uptime       : 99.5%
🌐 Total Requests/s : 2430
✅ MONITORING PIPELINE COMPLETE

## Tech Stack
- Python 3.12
- CSV data pipelines
- Git / GitHub
- Power BI / Tableau (dashboard visualisation)

## Live Dashboard
🔗 [View Tableau Dashboard](https://public.tableau.com/app/profile/akshitha.anumula/viz/SuperstoreSalesDashboard-AnumulaAkshitha/SuperstoreSalesDashboard-AnumulaAkshitha)

## Branching Strategy
feature/monitoring-pipeline → dev → main

## Key Concepts Demonstrated
- Threshold-based alerting (SLI/SLO monitoring)
- Automated KPI report generation
- Infrastructure observability pipeline
- Multi-server health tracking
- DevOps on-call monitoring simulation