"""Tests for sample data integrity."""

from sample_data import get_servers, get_services, get_alerts


def test_servers_not_empty():
    servers = get_servers()
    assert len(servers) > 0


def test_server_structure():
    servers = get_servers()
    required_keys = {"name", "status", "cpu_pct", "mem_pct", "disk_pct"}
    for s in servers:
        assert required_keys.issubset(s.keys())


def test_services_running():
    services = get_services()
    assert len(services) >= 2
    for svc in services:
        assert svc["status"] in ("running", "stopped", "degraded")
