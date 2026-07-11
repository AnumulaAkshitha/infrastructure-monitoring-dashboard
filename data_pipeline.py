# data_pipeline.py
# WHY: In real DevOps, dashboards don't get data manually
# A pipeline automatically fetches, cleans and prepares data
# This simulates how Prometheus/Grafana collect system metrics

import csv
import json
import time
from datetime import datetime

def fetch_metrics():
    # WHY: Simulates fetching data from a REST API / system monitor
    print("=" * 45)
    print("📡 FETCHING SYSTEM METRICS...")
    print("=" * 45)
    time.sleep(1)
    
    # Simulated infrastructure KPI data
    metrics = [
        {"timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
         "server": "prod-server-01", "cpu_usage": 72,
         "memory_usage": 65, "uptime": 99.9, "requests_per_sec": 1250},
        {"timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
         "server": "prod-server-02", "cpu_usage": 45,
         "memory_usage": 80, "uptime": 98.7, "requests_per_sec": 980},
        {"timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
         "server": "staging-server-01", "cpu_usage": 30,
         "memory_usage": 40, "uptime": 100.0, "requests_per_sec": 200},
    ]
    print(f"✅ Fetched metrics from {len(metrics)} servers\n")
    return metrics

def check_alerts(metrics):
    # WHY: Threshold-based alerting — if CPU > 70% or uptime < 99%
    # alert the DevOps team. This is exactly how PagerDuty/Grafana works
    print("=" * 45)
    print("🚨 CHECKING ALERT THRESHOLDS...")
    print("=" * 45)
    alerts = []
    for m in metrics:
        if m["cpu_usage"] > 70:
            alerts.append(f"⚠️  HIGH CPU on {m['server']}: {m['cpu_usage']}%")
        if m["memory_usage"] > 75:
            alerts.append(f"⚠️  HIGH MEMORY on {m['server']}: {m['memory_usage']}%")
        if m["uptime"] < 99:
            alerts.append(f"🔴 LOW UPTIME on {m['server']}: {m['uptime']}%")
    
    if alerts:
        for alert in alerts:
            print(alert)
    else:
        print("✅ All systems within normal thresholds")
    print()
    return alerts

def generate_report(metrics):
    # WHY: Auto-generate a CSV report for the dashboard
    # In real DevOps this feeds into Grafana/Power BI automatically
    print("=" * 45)
    print("📊 GENERATING KPI REPORT...")
    print("=" * 45)
    
    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=metrics[0].keys())
        writer.writeheader()
        writer.writerows(metrics)
    
    # Summary KPIs
    avg_cpu = sum(m["cpu_usage"] for m in metrics) / len(metrics)
    avg_uptime = sum(m["uptime"] for m in metrics) / len(metrics)
    total_rps = sum(m["requests_per_sec"] for m in metrics)
    
    print(f"  📈 Avg CPU Usage    : {avg_cpu:.1f}%")
    print(f"  💾 Avg Uptime       : {avg_uptime:.1f}%")
    print(f"  🌐 Total Requests/s : {total_rps}")
    print(f"  📁 Report saved     : {filename}")
    print(f"✅ KPI Report generated successfully\n")
    return filename

def run_pipeline():
    print("\n" + "=" * 45)
    print("⚙️  MONITORING PIPELINE STARTED")
    print(f"🕐 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 45 + "\n")
    
    # Step 1 — Fetch metrics
    metrics = fetch_metrics()
    
    # Step 2 — Check alerts
    alerts = check_alerts(metrics)
    
    # Step 3 — Generate report
    report = generate_report(metrics)
    
    print("=" * 45)
    print("✅ MONITORING PIPELINE COMPLETE")
    print(f"📊 Dashboard data ready for Power BI / Tableau")
    print("=" * 45 + "\n")

if __name__ == "__main__":
    run_pipeline()