"""
Virtu Financial — Systems Engineer POC
Infrastructure Health Monitor

Demonstrates systems administration capabilities: server health checks,
service status monitoring, and automated alerting.
"""

from sample_data import get_servers, get_services, get_alerts


def check_infrastructure():
    """Run infrastructure health check."""
    servers = get_servers()
    services = get_services()
    alerts = get_alerts()

    print("=" * 60)
    print(f"  Virtu Financial — Infrastructure Health Monitor")
    print("=" * 60)

    print(f"\n--- Server Status ({len(servers)}) ---")
    for s in servers:
        status_icon = "OK" if s["status"] == "healthy" else "WARN" if s["status"] == "degraded" else "CRIT"
        print(f"  [{status_icon}] {s['name']} | CPU: {s['cpu_pct']}% | Mem: {s['mem_pct']}% | Disk: {s['disk_pct']}%")

    print(f"\n--- Services ({len(services)}) ---")
    for svc in services:
        print(f"  [{svc['status'].upper()}] {svc['name']} | Uptime: {svc['uptime']}")

    print(f"\n--- Active Alerts ({len(alerts)}) ---")
    for a in alerts:
        print(f"  [{a['severity']}] {a['message']} ({a['source']})")

    healthy = sum(1 for s in servers if s["status"] == "healthy")
    print(f"\nOverall: {healthy}/{len(servers)} servers healthy")
    return {"servers": servers, "services": services, "alerts": alerts}


if __name__ == "__main__":
    check_infrastructure()
