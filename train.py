"""Train regression and classification models and export evaluation metrics."""
import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import (mean_absolute_error, mean_squared_error, r2_score,
                             accuracy_score, precision_score, recall_score, f1_score,
                             confusion_matrix)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from generate_data import generate_dataset

NUM = ["distance_km", "packages_on_route", "dispatch_hour", "weekday", "promised_minutes"]
CAT = ["traffic_level", "weather", "delivery_zone"]
FEATURES = NUM + CAT

def make_preprocessor():
    return ColumnTransformer([
        ("numeric", Pipeline([("imputer", SimpleImputer(strategy="median")),
                              ("scaler", StandardScaler())]), NUM),
        ("categorical", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                                  ("onehot", OneHotEncoder(handle_unknown="ignore"))]), CAT)
    ])

def run_training():
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "synthetic_delivery_data.csv"
    if not data_path.exists():
        generate_dataset(output=str(data_path))
    df = pd.read_csv(data_path)
    X, y = df[FEATURES], df["actual_delivery_minutes"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42)
    reg = Pipeline([("preprocessor", make_preprocessor()),
                    ("model", RandomForestRegressor(n_estimators=250, max_depth=12,
                                                    min_samples_leaf=2, random_state=42, n_jobs=-1))])
    reg.fit(X_train, y_train)
    pred = reg.predict(X_test)
    regression = {
        "model": "RandomForestRegressor",
        "rows": int(len(df)), "train_rows": int(len(X_train)), "test_rows": int(len(X_test)),
        "MAE_minutes": round(float(mean_absolute_error(y_test, pred)), 3),
        "RMSE_minutes": round(float(np.sqrt(mean_squared_error(y_test, pred))), 3),
        "R2": round(float(r2_score(y_test, pred)), 4)
    }
    models_dir, outputs_dir = root/"models", root/"outputs"
    models_dir.mkdir(exist_ok=True); outputs_dir.mkdir(exist_ok=True)
    joblib.dump(reg, models_dir/"delivery_time_model.joblib")
    (outputs_dir/"regression_metrics.json").write_text(json.dumps(regression, indent=2))

    y_class = df["late_over_15min"]
    Xtr, Xte, ytr, yte = train_test_split(X, y_class, test_size=.2, random_state=42, stratify=y_class)
    clf = Pipeline([("preprocessor", make_preprocessor()),
                    ("model", RandomForestClassifier(n_estimators=250, max_depth=12,
                                                     min_samples_leaf=2, class_weight="balanced",
                                                     random_state=42, n_jobs=-1))])
    clf.fit(Xtr, ytr); cp = clf.predict(Xte)
    classification = {
        "model": "RandomForestClassifier", "target": "late_over_15min",
        "accuracy": round(float(accuracy_score(yte, cp)), 4),
        "precision": round(float(precision_score(yte, cp, zero_division=0)), 4),
        "recall": round(float(recall_score(yte, cp, zero_division=0)), 4),
        "f1": round(float(f1_score(yte, cp, zero_division=0)), 4),
        "confusion_matrix": confusion_matrix(yte, cp).tolist()
    }
    joblib.dump(clf, models_dir/"late_risk_model.joblib")
    (outputs_dir/"classification_metrics.json").write_text(json.dumps(classification, indent=2))

    # OLS demonstration: beta = pinv(X'X) X'y
    A = np.column_stack([np.ones(len(df)), df[["distance_km", "packages_on_route", "promised_minutes"]].values])
    b = np.linalg.pinv(A.T @ A) @ A.T @ df["actual_delivery_minutes"].values
    ols = {"features": ["intercept", "distance_km", "packages_on_route", "promised_minutes"],
           "coefficients": [round(float(v), 6) for v in b],
           "gram_matrix_determinant": float(np.linalg.det(A.T @ A))}
    (outputs_dir/"ols_coefficients.json").write_text(json.dumps(ols, indent=2))
    print("Training complete. Metrics saved in outputs/.")
    print(json.dumps(regression, indent=2))
    print(json.dumps(classification, indent=2))

if __name__ == "__main__":
    run_training()
