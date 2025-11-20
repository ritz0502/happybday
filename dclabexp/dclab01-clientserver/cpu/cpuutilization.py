import psutil
import time
# Get CPU usage percentage (over 1 second)
cpu_percent = psutil.cpu_percent(interval=1)
print(f"CPU Utilization: {cpu_percent}%")
def system_summary():
    print(f"CPU Cores (logical): {psutil.cpu_count()}")
    print(f"CPU Cores (physical): {psutil.cpu_count(logical=False)}")
    print(f"Total CPU Usage: {psutil.cpu_percent(interval=1)}%")
    print(f"Memory Usage: {psutil.virtual_memory().percent}%")
    print(f"Disk Usage: {psutil.disk_usage('/').percent}%")
    print(f"Battery Info: {psutil.sensors_battery() if hasattr(psutil, 'sensors_battery') else 'N/A'}")
system_summary()
