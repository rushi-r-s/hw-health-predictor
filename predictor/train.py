import argparse, pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

ap = argparse.ArgumentParser()
ap.add_argument("--metrics", required=True)
ap.add_argument("--labels", required=True)   # CSV with column: failure_within_72h (0/1)
ap.add_argument("--model", default="predictor/model.pkl")
args = ap.parse_args()

X = pd.read_csv(args.metrics).drop(columns=["ts"])
y = pd.read_csv(args.labels)["failure_within_72h"]

clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X, y)
joblib.dump(clf, args.model)
print("Saved model ->", args.model)
