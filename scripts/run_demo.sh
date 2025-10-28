#!/usr/bin/env bash
set -euo pipefail
python collector/collector.py --out data/sample_metrics.csv --interval 2 --duration 10
python predictor/train.py --metrics data/sample_metrics.csv --labels data/sample_labels.csv --model predictor/model.pkl
python predictor/predict.py --metrics data/sample_metrics.csv --model predictor/model.pkl
