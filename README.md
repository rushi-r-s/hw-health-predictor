# Hardware Health Predictor (PoC)

Forecast hardware failures using CPU temperature, fan speed, memory error counts, and disk SMART data.

## What it does
- Collects metrics via a custom collector (psutil + smartctl) and optional Prometheus textfile exporter.
- Trains a simple model (pandas + scikit-learn) to estimate failure probability in the next 72 hours.
- Outputs risk classes (High/Medium/Low) and includes an example Grafana dashboard.

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Collect sample metrics (5 min)
python collector/collector.py --out data/sample_metrics.csv --interval 10 --duration 300

# Train & predict (uses stub labels)
python predictor/train.py --metrics data/sample_metrics.csv --labels data/sample_labels.csv --model predictor/model.pkl
python predictor/predict.py --metrics data/sample_metrics.csv --model predictor/model.pkl
