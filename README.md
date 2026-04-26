# Load Balancer Prediction System

A real-time load balancing system that collects server metrics, predicts memory usage using ML, and decides traffic routing.

## Project Structure

```
load_balancer_project/
├── backend/
│   ├── main.py          # Entry point, runs the prediction loop
│   ├── collector.py     # Collects CPU & memory metrics using psutil
│   ├── database.py      # MySQL connection and data insertion
│   ├── predictor.py     # Trains LinearRegression model on stored metrics
│   ├── balancer.py      # Load balancing decision logic
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── index.html       # Dashboard UI
│   ├── style.css        # Dashboard styles
│   └── script.js        # Fetches metrics from backend API
└── README.md
```

## Setup

### Backend
```bash
cd backend
pip install -r requirements.txt
python main.py
```

### Frontend
Open `frontend/index.html` in a browser.

## How It Works
1. `collector.py` reads live CPU & memory usage every 5 seconds
2. Metrics are stored in MySQL (`loadbalancer` database, `metrics` table)
3. `predictor.py` trains a Linear Regression model on stored data
4. `balancer.py` decides: if predicted memory > 70% → shift to Server 2
5. Frontend dashboard displays live metrics via API
