import psutil 
import datetime

# Threshold values
CPU_THRESHOLD = 80  # %
MEMORY_THRESHOLD = 80  # %
DISK_THRESHOLD = 80  # %

log_file = "system_health_log.txt"

def log_message(message):
    with open(log_file, "a") as file:
        timestamp = datetime.datetime.now()
        file.write(f"[{timestamp}] {message}\n")
    print(message)

def check_system_health():
    cpu_usage = psutil.cpu_percent()
    memory_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage('/').percent
    running_processes = len(psutil.pids())

    log_message(f"CPU Usage: {cpu_usage}%")
    log_message(f"Memory Usage: {memory_usage}%")
    log_message(f"Disk Usage: {disk_usage}%")
    log_message(f"Running Processes: {running_processes}")

    if cpu_usage > CPU_THRESHOLD:
        log_message("⚠️ Alert: CPU usage exceeded threshold!")

    if memory_usage > MEMORY_THRESHOLD:
        log_message("⚠️ Alert: Memory usage exceeded threshold!")

    if disk_usage > DISK_THRESHOLD:
        log_message("⚠️ Alert: Disk usage exceeded threshold!")

if __name__ == "__main__":
    check_system_health()
