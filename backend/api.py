# api.py
from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd
import webbrowser
import threading
import os
from collector import collect_metrics
from database import insert_metrics
from predictor import train_models
from balancer import balance_load, servers

app = Flask(__name__)
CORS(app)

@app.route("/metrics")
def metrics():
    data = collect_metrics()
    insert_metrics(data)

    models = train_models()

    lr_predicted = None
    rf_predicted = None
    lr_accuracy = None
    rf_accuracy = None
    decision = "Not enough data yet (need 10+ readings)"

    if models:
        cpu_input = pd.DataFrame([[data["cpu"]]], columns=["cpu"])
        lr_predicted = round(float(models["lr"].predict(cpu_input)[0]), 2)
        rf_predicted = round(float(models["rf"].predict(cpu_input)[0]), 2)
        lr_accuracy = models["lr_accuracy"]
        rf_accuracy = models["rf_accuracy"]
        best_predicted = rf_predicted if rf_accuracy >= lr_accuracy else lr_predicted
        decision = balance_load(best_predicted)

    return jsonify({
        "cpu": data["cpu"],
        "memory": data["memory"],
        "lr_predicted": lr_predicted,
        "rf_predicted": rf_predicted,
        "lr_accuracy": lr_accuracy,
        "rf_accuracy": rf_accuracy,
        "decision": decision,
        "servers": servers,
        "timestamp": str(data["timestamp"])
    })

if __name__ == "__main__":
    frontend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend", "index.html"))
    threading.Timer(1.5, lambda: webbrowser.open(f"file:///{frontend_path}")).start()
    app.run(debug=False, port=5000)
