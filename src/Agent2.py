from collections import deque
from datetime import datetime
import numpy as np

class AutonomousEnergyAgent:
    """
    Agent 2: Fully Autonomous & Context-Aware Energy Management Agent

    - Maintains internal battery state (SoC)
    - Handles data gaps using environmental baseline
    - Uses utility-based decision making
    - Adapts decisions based on forecast confidence
    """

    def __init__(self):
        self.battery_soc = None  # Unknown initially
        self.memory = deque(maxlen=24)

        # Goal weights
        self.goals = {
            "maximize_solar": 1.0,
            "grid_saving": 0.8,
            "battery_safety": 0.9
        }

    def _get_environmental_baseline(self, current_dt):
        """
        Estimate battery SOC when sensor/state information is unavailable.
        """
        hour = current_dt.hour
        if 6 <= hour <= 10:
            return 30.0
        elif 11 <= hour <= 16:
            return 70.0
        elif 17 <= hour <= 21:
            return 85.0
        else:
            return 50.0

    def _check_data_gap(self, current_dt):
        """
        Detect large temporal gaps between decisions.
        """
        if not self.memory:
            return True

        last_time = self.memory[-1]["time"]
        gap_hours = (current_dt - last_time).total_seconds() / 3600
        return gap_hours > 1.5

    def decide(self, current_ghi, forecast_ghi, current_dt):
        """
        Core decision-making logic.
        """

        # 1. SOC Initialization / Gap Handling
        if self.battery_soc is None or self._check_data_gap(current_dt):
            self.battery_soc = self._get_environmental_baseline(current_dt)

        soc = self.battery_soc

        # 2. Forecast Confidence Estimation
        error_margin = abs(current_ghi - forecast_ghi)
        confidence = max(0.1, 1 - error_margin / max(current_ghi, 200))

        # 3. Utility Scoring
        scores = {}

        # Charge Battery
        scores["Charge Battery"] = (
            (current_ghi / 900)
            * (max(0, 100 - soc) / 100)
            * confidence
            * self.goals["maximize_solar"]
        )

        # Use Battery
        scores["Use Battery"] = (
            (soc / 100)
            * (1 - forecast_ghi / 1000)
            * self.goals["grid_saving"]
        )

        # Use Grid (battery protection)
        scores["Use Grid"] = (
            max(0, 25 - soc) / 25
        ) * self.goals["battery_safety"]

        # 4. Action Selection
        best_action = max(scores, key=scores.get)

        # 5. SOC Transition (short-term simulation)
        if best_action == "Charge Battery":
            soc_change = +12
            reason = f"High solar availability ({current_ghi:.1f} W/m²). Charging battery."
        elif best_action == "Use Battery":
            soc_change = -8
            reason = f"Low forecast ({forecast_ghi:.1f} W/m²). Using stored energy."
        else:
            soc_change = -2  # standby losses
            reason = "Battery protection mode. Grid supports the load."

        new_soc = min(100, max(0, soc + soc_change))
        self.battery_soc = new_soc

        # 6. Memory Update (learning trace)
        self.memory.append({
            "time": current_dt,
            "current_ghi": current_ghi,
            "forecast_ghi": forecast_ghi,
            "confidence": confidence,
            "action": best_action,
            "soc_before": soc,
            "soc_after": new_soc
        })

        return {
            "Recommendation": best_action,
            "Logic": reason,
            "Confidence_Level": f"{confidence * 100:.1f}%",
            "Initial_SOC": f"{soc:.1f}%",
            "Final_SOC": f"{new_soc:.1f}%"
        }

    def step(self, current_ghi, lstm_prediction, current_dt):
        return self.decide(current_ghi, lstm_prediction, current_dt)