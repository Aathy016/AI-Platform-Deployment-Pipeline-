from fastapi import FastAPI
from model import predict
import time
import logging
from datetime import datetime

app = FastAPI()

# -------------------------------
# App State (Metrics)
# -------------------------------
start_time = time.time()
request_count = 0
error_count = 0

# -------------------------------
# Logging Setup
# -------------------------------
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

log_storage = []  # in-memory logs for dashboard


def add_log(message, level="INFO"):
    log_entry = f"{datetime.now().strftime('%H:%M:%S')} [{level}] {message}"
    log_storage.append(log_entry)

    if level == "ERROR":
        logging.error(message)
    elif level == "WARNING":
        logging.warning(message)
    else:
        logging.info(message)


# -------------------------------
# Routes
# -------------------------------
@app.get("/")
def home():
    return {"message": "AI Platform Running 🚀"}


@app.get("/predict")
def get_prediction(text: str):
    global request_count, error_count

    request_count += 1
    start = time.time()

    try:
        result = predict(text)

        # Fake logic for demo enhancement
        severity = "Low"
        confidence = 0.85

        if "error" in text.lower():
            severity = "High"
            confidence = 0.95
            error_count += 1
            add_log(f"Error detected in input: {text}", "ERROR")
        else:
            add_log(f"Processed request: {text}", "INFO")

        latency = round((time.time() - start) * 1000, 2)

        return {
            "prediction": result,
            "severity": severity,
            "confidence": confidence,
            "latency_ms": latency
        }

    except Exception as e:
        error_count += 1
        add_log(f"Prediction failed: {str(e)}", "ERROR")

        return {
            "prediction": "Failed",
            "severity": "Critical",
            "confidence": 0.0
        }


@app.get("/metrics")
def get_metrics():
    uptime = round(time.time() - start_time, 2)

    return {
        "requests": request_count,
        "errors": error_count,
        "uptime": f"{uptime} sec"
    }


@app.get("/logs")
def get_logs():
    return log_storage[-20:]  # last 20 logs