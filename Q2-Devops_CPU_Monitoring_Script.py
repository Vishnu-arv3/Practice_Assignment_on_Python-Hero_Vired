import psutil
import time

def monitor_cpu(threshold=80):
    """
    Continuously monitors CPU usage and alerts if it exceeds threshold.
    """

    print("Monitoring CPU usage... Press Ctrl+C to stop.\n")

    try:
        while True:
            cpu_usage = psutil.cpu_percent(interval=1)

            if cpu_usage > threshold:
                print(f"⚠️ Alert! CPU usage exceeds threshold: {cpu_usage}%")
            else:
                print(f"CPU Usage: {cpu_usage}%")

            time.sleep(1)

    except KeyboardInterrupt:
        print("\n🛑 Monitoring stopped by user.")

    except Exception as e:
        print(f"❌ Error occurred: {e}")


if __name__ == "__main__":
    monitor_cpu()