# main.py
import time
import pandas as pd
from collector import collect_metrics
from database import insert_metrics
from predictor import train_models
from balancer import balance_load

print("Load Balancing Prediction System Started...")

while True:
    data = collect_metrics()
    insert_metrics(data)

    models = train_models()

    if models:
        cpu_input = pd.DataFrame([[data["cpu"]]], columns=["cpu"])
        lr_predicted = round(float(models["lr"].predict(cpu_input)[0]), 2)
        rf_predicted = round(float(models["rf"].predict(cpu_input)[0]), 2)
        decision = balance_load(rf_predicted)

        print(f"CPU: {data['cpu']}% | Memory: {data['memory']}%")
        print(f"LR Predicted: {lr_predicted}% | RF Predicted: {rf_predicted}%")
        print(f"LR Accuracy: {models['lr_accuracy']}% | RF Accuracy: {models['rf_accuracy']}%")
        print(f"Decision: {decision}")
        print("-" * 40)

    time.sleep(5)
