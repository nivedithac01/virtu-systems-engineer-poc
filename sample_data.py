"""
Sample data for Virtu Financial Infrastructure Health Monitor.
"""


def get_servers():
    return [
        {"name": "prod-web-01", "status": "healthy", "cpu_pct": 42, "mem_pct": 67, "disk_pct": 55},
        {"name": "prod-web-02", "status": "healthy", "cpu_pct": 38, "mem_pct": 61, "disk_pct": 52},
        {"name": "prod-db-01", "status": "degraded", "cpu_pct": 88, "mem_pct": 91, "disk_pct": 73},
        {"name": "prod-app-01", "status": "healthy", "cpu_pct": 55, "mem_pct": 70, "disk_pct": 48},
    ]


def get_services():
    return [
        {"name": "Active Directory", "status": "running", "uptime": "99.98%"},
        {"name": "Exchange Online", "status": "running", "uptime": "99.95%"},
        {"name": "VPN Gateway", "status": "running", "uptime": "99.90%"},
        {"name": "DNS (Primary)", "status": "running", "uptime": "100%"},
    ]


def get_alerts():
    return [
        {"severity": "WARNING", "message": "prod-db-01 CPU > 85%", "source": "Monitoring Agent"},
        {"severity": "WARNING", "message": "prod-db-01 Memory > 90%", "source": "Monitoring Agent"},
        {"severity": "INFO", "message": "SSL certificate expires in 14 days", "source": "Certificate Monitor"},
    ]
