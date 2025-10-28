import argparse, pandas as pd, joblib

ap = argparse.ArgumentParser()
ap.add_argument("--metrics", required=True)
ap.add_argument("--model", required=True)
args = ap.parse_args()

X = pd.read_csv(args.metrics).drop(columns=["ts"])
clf = joblib.load(args.model)
proba = clf.predict_proba(X)[:, 1]
print("Latest failure probability:", round(float(proba.iloc[-1]), 3) if hasattr(proba, "iloc") else round(float(proba[-1]), 3))
