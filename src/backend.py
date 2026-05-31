# ============================================================
# backend.py  (CLEAN VERSION FOR PYTEST)
# Keep only imports, constants, and functions
# No model loading
# No direct execution
# No training code
# ============================================================

import pandas as pd
import numpy as np
from pvlib.solarposition import get_solarposition
from sklearn.preprocessing import RobustScaler

# ------------------------------------------------------------
# CONSTANTS
# ------------------------------------------------------------

LATITUDE = 33.6844
LONGITUDE = 73.0479

TARGET_COLUMN = "GHI_corr_Avg"
SEQUENCE_LENGTH = 24
TEST_SIZE = 0.2

LIMITS = {
    "GHI_corr_Avg": (0, 1300),
    "DNI_corr_Avg": (0, 1200),
    "DHI_corr_Avg": (0, 600),
    "Tair_Avg": (-10, 55),
    "RH_Avg": (0, 100),
    "WS_WVc(1)": (0, 40),
    "WS_WVc(2)": (0, 40),
    "WS_WVc(3)": (0, 40),
}

RAD_COLS = ["GHI_corr_Avg", "DNI_corr_Avg", "DHI_corr_Avg"]

FEATURE_COLS = [
    "DNI_corr_Avg",
    "DHI_corr_Avg",
    "Tair_Avg",
    "RH_Avg",
    "WS_WVc(1)",
    "sun_elev",
    "hour_sin",
    "hour_cos",
    "month_sin",
    "month_cos",
    "GHI_lag1",
    "GHI_lag24",
    "GHI_rolling_6h_mean",
    "GHI_rolling_6h_std",
    "CSI_lag1",
    "DNI_DHI_ratio",
    "is_suspect",
]

# ============================================================
# DATA LOADING
# ============================================================

def load_and_preprocess_hourly(file_path):
    """Load Excel data and resample hourly."""

    df = pd.read_excel(file_path, engine="openpyxl", header=0)
    df.columns = df.columns.str.strip()

    df["TMSTAMP"] = pd.to_datetime(
        df["TMSTAMP"],
        format="%d-%m-%Y %H:%M",
        errors="coerce"
    )

    df = (
        df.dropna(subset=["TMSTAMP"])
          .sort_values("TMSTAMP")
          .drop_duplicates("TMSTAMP")
          .set_index("TMSTAMP")
    )

    raw_ghi = df["GHI_corr_Avg"].copy()

    df_hourly = df.resample("1h").mean()
    raw_ghi_hourly = raw_ghi.resample("1h").mean()

    df_hourly = df_hourly.tz_localize("Asia/Karachi")

    return df_hourly, raw_ghi_hourly


# ============================================================
# CLEANING
# ============================================================

def clean_data(df):
    """Apply physical cleaning rules."""

    solpos = get_solarposition(
        df.index,
        latitude=LATITUDE,
        longitude=LONGITUDE
    )

    df["sun_elev"] = solpos["elevation"]

    day = df["sun_elev"] > 0
    night = df["sun_elev"] <= 0

    for col in RAD_COLS:
        df[col] = df[col].clip(lower=0)

    df.loc[night, RAD_COLS] = 0

    for col, (lo, hi) in LIMITS.items():
        if col in df.columns:
            df[col] = df[col].clip(lo, hi)

    df["is_suspect"] = (
        df["GHI_corr_Avg"] < df["DHI_corr_Avg"]
    ).astype(int)

    return df


# ============================================================
# FEATURE ENGINEERING
# ============================================================

def engineer_features(df):
    """Create ML features."""

    df["hour_sin"] = np.sin(2 * np.pi * df.index.hour / 24)
    df["hour_cos"] = np.cos(2 * np.pi * df.index.hour / 24)

    df["month_sin"] = np.sin(2 * np.pi * df.index.month / 12)
    df["month_cos"] = np.cos(2 * np.pi * df.index.month / 12)

    df["day_of_year_sin"] = np.sin(
        2 * np.pi * df.index.dayofyear / 365
    )
    df["day_of_year_cos"] = np.cos(
        2 * np.pi * df.index.dayofyear / 365
    )

    df["GHI_lag1"] = df[TARGET_COLUMN].shift(1)
    df["GHI_lag24"] = df[TARGET_COLUMN].shift(24)

    df["GHI_rolling_6h_mean"] = (
        df[TARGET_COLUMN].shift(1).rolling(6).mean()
    )

    df["GHI_rolling_6h_std"] = (
        df[TARGET_COLUMN].shift(1).rolling(6).std()
    )

    df["GHI_daily_max"] = df.groupby(
        df.index.date
    )[TARGET_COLUMN].transform("max")

    df["CSI_lag1"] = (
        df[TARGET_COLUMN].shift(1)
        / (df["GHI_daily_max"].shift(1) + 1e-6)
    )

    df.drop(columns=["GHI_daily_max"], inplace=True)

    df["DNI_DHI_ratio"] = (
        df["DNI_corr_Avg"]
        / (df["DHI_corr_Avg"] + 1e-6)
    )

    df["DNI_DHI_ratio"] = df["DNI_DHI_ratio"].clip(0, 20)

    return df


# ============================================================
# SEQUENCE CREATION
# ============================================================

def create_sequences(df, feature_cols, sequence_length=SEQUENCE_LENGTH):
    """Create LSTM sequences."""

    feature_scaler = RobustScaler()
    target_scaler = RobustScaler()

    X_data = df[feature_cols].values
    y_data = df[TARGET_COLUMN].values.reshape(-1, 1)

    X_scaled = feature_scaler.fit_transform(X_data)
    y_scaled = target_scaler.fit_transform(y_data)

    X, y, timestamps = [], [], []

    for i in range(len(df) - sequence_length):
        X.append(X_scaled[i:i + sequence_length])
        y.append(y_scaled[i + sequence_length, 0])
        timestamps.append(df.index[i + sequence_length])

    return (
        np.array(X),
        np.array(y),
        np.array(timestamps),
        feature_scaler,
        target_scaler
    )


# ============================================================
# SPLIT
# ============================================================

def sequential_split(X, y, timestamps, test_size=TEST_SIZE):
    """Time-series split."""

    split_index = int(len(X) * (1 - test_size))

    X_train = X[:split_index]
    y_train = y[:split_index]

    X_test = X[split_index:]
    y_test = y[split_index:]

    timestamps_test = timestamps[split_index:]

    return X_train, y_train, X_test, y_test, timestamps_test


# ============================================================
# INVERSE SCALE
# ============================================================

def inverse_scale_predictions(values, scaler):
    """Inverse transform predictions."""

    return scaler.inverse_transform(
        values.reshape(-1, 1)
    ).flatten()