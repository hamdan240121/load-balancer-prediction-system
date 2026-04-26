# predictor.py
import pandas as pd
import mysql.connector
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

def fetch_data():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hamdan_2310",
        database="loadbalancer"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT cpu, memory FROM metrics")
    rows = cursor.fetchall()
    df = pd.DataFrame(rows, columns=["cpu", "memory"])
    conn.close()
    return df


def train_models():
    df = fetch_data()

    if len(df) < 10:
        return None

    X = df[["cpu"]]
    y = df["memory"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    lr = LinearRegression()
    lr.fit(X_train, y_train)
    lr_accuracy = round(r2_score(y_test, lr.predict(X_test)) * 100, 2)

    rf = RandomForestRegressor(n_estimators=10, random_state=42)
    rf.fit(X_train, y_train)
    rf_accuracy = round(r2_score(y_test, rf.predict(X_test)) * 100, 2)

    return {
        "lr": lr,
        "rf": rf,
        "lr_accuracy": lr_accuracy,
        "rf_accuracy": rf_accuracy
    }
