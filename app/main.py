from fastapi import FastAPI
from model import predict
from self_heal import handle_error_spike

app = FastAPI()

logs = []

@app.get("/")
def home():
    return {"message": "AI Platform Running 🚀"}

@app.get("/predict")
def get_prediction(text: str):
    result = predict(text)

    log_entry = f"PREDICTION: {result}"
    logs.append(log_entry)

    # simulate error detection
    error_count = sum(1 for l in logs if "ERROR" in l)

    action = handle_error_spike(error_count)

    return {
        "prediction": result,
        "action": action
    }

@app.get("/logs")
def get_logs():
    return logs