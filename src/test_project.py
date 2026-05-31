
import pandas as pd
import numpy as np
from datetime import datetime

from Agent2 import AutonomousEnergyAgent
import pytest

from sklearn.preprocessing import RobustScaler

from backend import (
    create_sequences,
    clean_data,
    engineer_features,
    load_and_preprocess_hourly,
    sequential_split,
    inverse_scale_predictions
)
# ---------------------------------------------------
# Test 1: File loads and hourly resampling works
# ---------------------------------------------------
def test_load_and_preprocess_hourly():

    # Dummy sample dataset create
    sample = pd.DataFrame({
        "TMSTAMP": [
            "01-01-2024 00:00",
            "01-01-2024 00:10",
            "01-01-2024 00:20",
            "01-01-2024 01:00"
        ],
        "GHI_corr_Avg": [100, 110, 120, 130]
    })

    sample.to_excel("dummy.xlsx", index=False)

    df_hourly, raw = load_and_preprocess_hourly("dummy.xlsx")

    assert len(df_hourly) > 0
    assert "GHI_corr_Avg" in df_hourly.columns


# ---------------------------------------------------
# Test 2: No negative values after cleaning
# ---------------------------------------------------
def test_clean_data():


    dates = pd.date_range("2024-01-01", periods=5, freq="h")

    df = pd.DataFrame({
        "GHI_corr_Avg": [-10, 100, 200, -5, 300],
        "DNI_corr_Avg": [-2, 50, 100, 10, 200],
        "DHI_corr_Avg": [-1, 30, 60, 5, 100]
    }, index=dates)

    cleaned = clean_data(df)

    assert (cleaned["GHI_corr_Avg"] >= 0).all()
    assert "is_suspect" in cleaned.columns


# ---------------------------------------------------
# Test engineer_features
# ---------------------------------------------------
def test_engineer_features():

    dates = pd.date_range("2024-01-01", periods=30, freq="h")

    df = pd.DataFrame({
        "GHI_corr_Avg": np.random.rand(30) * 100,
        "DNI_corr_Avg": np.random.rand(30) * 100,
        "DHI_corr_Avg": np.random.rand(30) * 100,
        "Tair_Avg": np.random.rand(30) * 30,
        "RH_Avg": np.random.rand(30) * 100,
        "WS_WVc(1)": np.random.rand(30) * 10,
        "sun_elev": np.random.rand(30) * 50,
        "is_suspect": 0
    }, index=dates)

    result = engineer_features(df)

    assert "hour_sin" in result.columns
    assert "GHI_lag1" in result.columns
    assert "DNI_DHI_ratio" in result.columns


# ---------------------------
# Test 4 create_sequences
# ---------------------------
def test_create_sequences():

    dates = pd.date_range("2024-01-01", periods=50, freq="h")

    df = pd.DataFrame({
        "feature1": np.random.rand(50),
        "feature2": np.random.rand(50),
        "GHI_corr_Avg": np.random.rand(50)
    }, index=dates)

    X, y, t, fs, ts = create_sequences(
        df,
        ["feature1","feature2"],
        sequence_length=24
    )

    assert X.shape[1] == 24
    assert len(X) == len(y)

# ---------------------------
# Test 5 sequential_split
# ---------------------------
def test_sequential_split():

    X = np.random.rand(100,24,2)
    y = np.random.rand(100)
    t = np.arange(100)

    X_train, y_train, X_test, y_test, tt = sequential_split(
        X, y, t, test_size=0.2
    )

    assert len(X_train) == 80
    assert len(X_test) == 20


# ---------------------------
# Test 6 inverse scaling
# ---------------------------
def test_inverse_scale():

    scaler = RobustScaler()

    data = np.array([[10],[20],[30],[40]])
    scaler.fit(data)

    scaled = scaler.transform(data).flatten()

    output = inverse_scale_predictions(scaled, scaler)

    assert round(output[0]) == 10

# ------------------------------------------------
# Test 1: Agent SOC range
# ------------------------------------------------
def test_soc_range():
    agent = AutonomousEnergyAgent()
    result = agent.decide(500, 400, __import__('datetime').datetime.now())

    final_soc = float(result["Final_SOC"].replace("%",""))
    assert 0 <= final_soc <= 100

# ------------------------------------------------
# Test 2: Agent returns recommendation
# ------------------------------------------------
def test_agent_action():
    agent = AutonomousEnergyAgent()
    result = agent.decide(800, 700, datetime.now())

    assert result["Recommendation"] in [
        "Charge Battery",
        "Use Battery",
        "Use Grid"
    ]


