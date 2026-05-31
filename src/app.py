import streamlit as st
import numpy as np
import pandas as pd
import joblib
from tensorflow.keras.models import load_model
from datetime import datetime
from Agent2 import AutonomousEnergyAgent
import sys
sys.path.append("backend")

# ---------------- Page Configuration ----------------
st.set_page_config(
    page_title="Agentic Solar Forecast",
    layout="centered"
)

st.markdown(
    "<h1 style='text-align: center;'>Agentic Solar Intelligent System</h1>",
    unsafe_allow_html=True
)

@st.cache_resource
def load_all_assets():
    try:
        lstm = load_model('solar_model_hourly.keras')
        X = joblib.load('X_test.pkl')
        y = joblib.load('y_test.pkl')
        t_test = pd.to_datetime(joblib.load('timestamps_test.pkl'))
        scaler = joblib.load('target_scaler.pkl')
        return lstm, X, y, t_test, scaler
    except Exception as e:
        st.error(f"Asset loading failed: {e}")
        return [None] * 5

lstm_model, X_test, y_test, timestamps_test, target_scaler = load_all_assets()

# Initialize intelligent agent
if 'agent' not in st.session_state:
    st.session_state.agent = AutonomousEnergyAgent()

# ---------------- User Interface ----------------
if X_test is not None:
    st.subheader("Select Validation Timestamp")

    c1, c2, c3 = st.columns(3)
    year = c1.selectbox(
        "Year",
        sorted(timestamps_test.year.unique())
    )
    month = c2.selectbox(
        "Month",
        sorted(
            timestamps_test[timestamps_test.year == year].month.unique()
        )
    )
    day = c3.selectbox(
        "Day",
        sorted(
            timestamps_test[
                (timestamps_test.year == year)
                & (timestamps_test.month == month)
            ].day.unique()
        )
    )

    matching_hours = timestamps_test[
        (timestamps_test.year == year)
        & (timestamps_test.month == month)
        & (timestamps_test.day == day)
    ].hour.unique()

    hours = sorted(matching_hours)

    if len(hours) > 1:
        hour = st.select_slider(
            "Hour",
            options=hours
        )
    elif len(hours) == 1:
        hour = hours[0]
        st.info(f"Only one hour available: {hour}:00")
    else:
        st.error("No data available!")
        hour = None

    # ---------------- Execution ----------------
    if st.button("Run Agentic Intelligence") and hour is not None:
        target_time = pd.to_datetime(
            f"{year}-{month:02d}-{day:02d} {hour:02d}:00:00"
        )

        indices = np.where(timestamps_test == target_time)[0]

        if len(indices) > 0:
            idx = indices[0]

            # Agent 1: LSTM prediction
            raw_pred = lstm_model.predict(
                X_test[idx:idx + 1],
                verbose=0
            )
            lstm_p = max(
                float(
                    target_scaler.inverse_transform(raw_pred)[0][0]
                ),
                0
            )

            actual = float(
                target_scaler.inverse_transform(
                    y_test[idx].reshape(-1, 1)
                )[0][0]
            )

            # Agent 2: Decision reasoning
            res = st.session_state.agent.decide(
                actual,
                lstm_p,
                target_time
            )

            # ---------------- Results ----------------
            st.markdown("---")
            st.success(
                f"Predictive Analysis completed for "
                f"{target_time.strftime('%H:%M, %d %b %Y')}"
            )

            col1, col2, col3 = st.columns(3)
            col1.metric("Actual GHI", f"{actual:.1f} W/m²")
            col2.metric("LSTM Forecast", f"{lstm_p:.1f} W/m²")
            col3.metric(
                "Agent Confidence",
                f"{res['Confidence_Level']}"
            )

            st.subheader("Energy Managment Agent")

            with st.container():
                st.write(f"Action: `{res['Recommendation']}`")
                st.write(f"{res['Logic']}")
                st.write(
                    f"Battery SOC: "
                    f"{res['Initial_SOC']} → "
                    f"{res['Final_SOC']}"
                )
                final_soc_value = float(res['Final_SOC'].replace("%", ""))
                st.progress(final_soc_value / 100)


                st.caption(
                    "Initial SOC is estimated dynamically "
                    "based on the selected time context."
                )
        else:
            st.error(
                "No validation data available for the selected timestamp."
            )
