import os
import datetime

def restart_service():
    log = f"[{datetime.datetime.now()}] ACTION: Restarting service..."
    print(log)
    
    # Example (local simulation)
    os.system("echo Restarting app...")

    return log


def handle_error_spike(error_count):
    if error_count > 3:
        return restart_service()
    return "System stable ✅"