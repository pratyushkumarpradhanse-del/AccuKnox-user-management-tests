import requests
import datetime

log_file = "app_health_log.txt"

def log_status(message):
    with open(log_file, "a") as file:
        timestamp = datetime.datetime.now()
        file.write(f"[{timestamp}] {message}\n")
    print(message)

def check_application(url):
    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            log_status(f"✅ Application is UP | Status Code: {response.status_code}")
        else:
            log_status(f"❌ Application is DOWN | Status Code: {response.status_code}")

    except Exception as e:
        log_status(f"🚨 Application not reachable | Error: {str(e)}")

if __name__ == "__main__":
    app_url = "https://opensource-demo.orangehrmlive.com/"
    check_application(app_url)
