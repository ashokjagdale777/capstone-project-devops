import psutil


def get_system_metrics():
    """Fetch system metrics like CPU, Memory, and Disk usage, based on thresholds i.e. CPU > 10%."""
    cpu_percent = psutil.cpu_percent(interval=1)
    memory_percent = psutil.virtual_memory().percent
    disk_percent = psutil.disk_usage('/').percent

    cpu_threshold = 10
    status = "High CPU" if cpu_percent > cpu_threshold else "Healthy"

    return {
        "cpu_percent": cpu_percent,
        "memory_percent": memory_percent,
        "disk_percent": disk_percent,
        "cpu_threshold": cpu_threshold,
        "system_status": status
    }