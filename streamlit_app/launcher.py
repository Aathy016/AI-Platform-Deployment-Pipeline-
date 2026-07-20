import webbrowser
import subprocess
import time

subprocess.Popen(["streamlit", "run", "dashboard.py"])
time.sleep(3)
webbrowser.open("http://localhost:8501")
