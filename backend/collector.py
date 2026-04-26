# collector.py
import psutil
from datetime import datetime

def collect_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    timestamp = datetime.now()

    return {
        "timestamp": timestamp,
        "cpu": cpu,
        "memory": memory
    }
