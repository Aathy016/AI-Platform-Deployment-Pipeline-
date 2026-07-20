def predict(text: str):
    if "error" in text.lower():
        return "Issue detected ⚠️"
    return "All good ✅"
