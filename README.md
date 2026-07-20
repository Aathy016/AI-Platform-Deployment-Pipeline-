# 🚀 AI Platform Deployment Pipeline with Self-Healing

An end-to-end AI-powered system that monitors APIs, predicts failures, visualizes system health, and performs automatic self-healing actions.

---

## 🌟 Features

### 🔍 Monitoring
- Real-time API health tracking
- Request & error metrics
- System uptime monitoring

### 🧠 AI Prediction
- Predicts system issues from logs/messages
- Returns severity levels & confidence scores

### 📊 Dashboard (Streamlit)
- Live system metrics
- Error alerts & health status
- Request latency trends
- Prediction history tracking
- System logs visualization

### 🔁 Self-Healing System
- Automatically detects:
  - High error rates
  - API failures
- Triggers recovery actions:
  - Restart scripts
  - Alert logs
- Modular and extendable (`self_heal.py`)

---

## 🏗️ Project Structure


ai-platform-deployment/
│
├── app/
│ ├── main.py # FastAPI backend
│ ├── model.py # AI prediction logic
│ ├── self_heal.py # Self-healing engine 🔥
│
├── dashboard.py # Streamlit UI
├── requirements.txt
├── Dockerfile
├── README.md


---

## ⚙️ Tech Stack

- **Backend:** FastAPI
- **Frontend:** Streamlit
- **AI Logic:** Python (custom model)
- **Monitoring:** Custom metrics API
- **Automation:** Self-healing scripts
- **DevOps Ready:** Docker, CI/CD compatible

---



📈 Future Improvements
Kubernetes auto-restart integration
Prometheus + Grafana monitoring
Real ML model instead of rule-based
Alert system (Slack/Email)
Distributed microservices support