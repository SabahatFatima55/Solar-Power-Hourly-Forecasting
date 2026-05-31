# ☀️ AI-Powered Solar Energy Forecasting & Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-DeepLearning-orange)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)
![License](https://img.shields.io/badge/License-Academic-green)

### Hourly Solar Irradiance Forecasting using RNN & LSTM with Autonomous Energy Management

*Fatima Jinnah Women University — Department of Software Engineering*

</div>

---

# 📋 Table of Contents

* [Overview](#-overview)
* [Features](#-features)
* [Research Paper](#-research-paper)
* [System Architecture](#-system-architecture)
* [Dataset](#-dataset)
* [Models](#-models)
* [Results](#-results)
* [Technologies Used](#-technologies-used)
* [Project Structure](#-project-structure)
* [Installation](#-installation)
* [Usage](#-usage)
* [Testing](#-testing)
* [Known Issues](#-known-issues)
* [Future Work](#-future-work)
* [Authors](#-authors)
* [License](#-license)

---

# 🔍 Overview

This project presents an AI-powered multi-agent system for hourly solar irradiance forecasting and intelligent energy management.

The system uses deep learning models (RNN and LSTM) to predict Global Horizontal Irradiance (GHI) using historical solar radiation data from Islamabad, Pakistan. An autonomous utility-based energy agent then uses these predictions and battery State of Charge (SOC) to make smart energy decisions such as:

* Charge Battery
* Use Battery
* Use Grid

The project demonstrates how artificial intelligence can improve renewable energy efficiency, smart grid planning, and sustainable energy management.

After comparative evaluation, the LSTM model achieved superior performance over the RNN model across all forecasting metrics.

---

# ✨ Features

* Hourly GHI forecasting
* RNN vs LSTM performance comparison
* Autonomous utility-based energy management
* Battery State of Charge (SOC) simulation
* Interactive Streamlit dashboard
* TensorBoard model monitoring
* Automated testing using PyTest and Selenium
* Feature engineering and sequence generation
* Real-time decision recommendation system

---

# 📄 Research Paper

### Solar Power Hourly Forecasting Using Multi-Agentic System with RNN and LSTM Deep Learning Models: A Comparative Analysis

### Authors

* Dr. Saria Safdar
* Dr. Irum Matloob
* Umber Qasim
* Sabahat Fatima
* Zainab Shahid

### Institution

Fatima Jinnah Women University, Rawalpindi, Pakistan

### Abstract

This research presents hourly Global Horizontal Irradiance (GHI) forecasting using deep learning and intelligent energy management techniques. Two forecasting agents based on RNN and LSTM architectures were trained on the World Bank Solar Measurements Pakistan dataset.

The LSTM model achieved superior forecasting performance with improved MAE, RMSE, and R² score. A second autonomous agent was developed to make utility-based energy decisions using battery SOC and predicted solar irradiance.

The system was validated using unit testing, GUI testing, performance monitoring, integration testing, and static code analysis.

---

# 🏗️ System Architecture

```text
┌─────────────────────────────────────────────────────────┐
│                   AGENTIC SOLAR SYSTEM                  │
│                                                         │
│  ┌──────────────────────────────────────────────────┐   │
│  │                    AGENT 1                       │   │
│  │                                                  │   │
│  │  Raw Dataset ──► Preprocessing ──► Feature Eng  │   │
│  │                        │                         │   │
│  │              Scaling & Sequence (24h)            │   │
│  │                   ┌────┴────┐                    │   │
│  │                  RNN      LSTM                   │   │
│  │                   └────┬────┘                    │   │
│  │              GHI Prediction (next hour)          │   │
│  └──────────────────────┬───────────────────────────┘   │
│                         │                               │
│                    GHI Forecast                         │
│                         │                               │
│  ┌──────────────────────▼───────────────────────────┐   │
│  │                    AGENT 2                       │   │
│  │                                                  │   │
│  │  Current GHI + LSTM Forecast + Timestamp + SOC  │   │
│  │                         │                        │   │
│  │            Confidence Calculation                │   │
│  │                         │                        │   │
│  │              Utility Score Evaluation            │   │
│  │          ┌──────┬───────┴──────┐                 │   │
│  │    Charge Bat  Use Bat     Use Grid              │   │
│  │                         │                        │   │
│  │              Final SOC Calculation               │   │
│  └──────────────────────────────────────────────────┘   │
│                                                         │
│                  Streamlit Frontend UI                  │
└─────────────────────────────────────────────────────────┘
```

---

# 📊 Dataset

| Property        | Details                                        |
| --------------- | ---------------------------------------------- |
| Source          | World Bank ENERGYDATA.info                     |
| Dataset         | Solar Measurements Pakistan Islamabad WB-ESMAP |
| Period          | October 2014 – January 2017                    |
| Raw Size        | 131,795 rows × 17 columns                      |
| Interval        | 10 minutes → resampled to hourly               |
| Final Size      | 22,044 rows                                    |
| Location        | Islamabad, Pakistan                            |
| Target Variable | GHI — Global Horizontal Irradiance             |

---

# 🧠 Models

## Agent 1 — Recurrent Neural Network (RNN)

* Input Sequence Length: 24 Hours
* Features: 18
* Hidden Layers: 2
* Activation: tanh
* Optimizer: Adam
* Loss Function: Huber Loss

### Key Equation

```text
hₜ = σ(W·Xₜ + U·hₜ₋₁ + b)
```

### Limitation

RNN suffers from vanishing gradients, limiting long-term dependency learning.

---

## Agent 1 — Long Short-Term Memory (LSTM)

The LSTM model uses gated memory cells to preserve long-term dependencies and improve forecasting accuracy.

### Components

* Forget Gate
* Input Gate
* Output Gate
* Cell State
* Hidden State

### Advantage

LSTM effectively handles sequential solar irradiance patterns and significantly outperforms RNN.

---

## Agent 2 — Autonomous Energy Management

Agent 2 uses:

* Current GHI
* Predicted GHI
* Battery SOC
* Confidence Score

to intelligently select:

* Charge Battery
* Use Battery
* Use Grid

### SOC Update Logic

```python
if action == "Charge Battery":
    soc_final = min(100, soc + 12)

elif action == "Use Battery":
    soc_final = max(0, soc - 8)

else:
    soc_final = max(0, soc - 2)
```

---

# 📈 Results

| Metric        | RNN    | LSTM   |
| ------------- | ------ | ------ |
| MAE           | 19.75  | 18.27  |
| RMSE          | 43.86  | 41.16  |
| R² Score      | 0.9678 | 0.9716 |
| Daytime MAE   | 45.83  | 43.40  |
| Nighttime MAE | 1.44   | 0.54   |

### Key Findings

* LSTM achieved better forecasting accuracy.
* RNN validation showed unstable convergence.
* LSTM handled nighttime predictions more effectively.
* The autonomous energy agent successfully optimized SOC decisions.

---

# 🛠️ Technologies Used

* Python
* TensorFlow / Keras
* NumPy
* Pandas
* Scikit-learn
* Streamlit
* Selenium
* PyTest
* TensorBoard
* Matplotlib
* OpenPyXL
* Git & GitHub

---

# 📁 Project Structure

```text
solar-forecasting/
│
├── data/
├── notebooks/
├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── sequence_generator.py
│   ├── scaler.py
│   ├── models/
│   ├── agent/
│   └── evaluate.py
│
├── app/
├── saved_models/
├── logs/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/AI-Solar-Forecasting.git

cd AI-Solar-Forecasting
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🚀 Usage

## Run Streamlit Application

```bash
streamlit run app/streamlit_app.py
```

Open browser at:

```text
http://localhost:8501
```

### Application Features

* Select date and hour
* Predict hourly GHI
* Compare RNN vs LSTM outputs
* Get autonomous energy recommendation
* Monitor battery SOC

---

# 🧪 Testing

| Test Case          | Tool        | Status |
| ------------------ | ----------- | ------ |
| Data Preprocessing | PyTest      | PASSED |
| Model Evaluation   | TensorBoard | PASSED |
| Agent Logic        | PyTest      | PASSED |
| Streamlit UI       | Selenium    | PASSED |
| Code Quality       | Pylint      | PASSED |

## Run Tests

```bash
pytest tests/ -v
```

## Run Pylint

```bash
pylint src/
```

---

# 🐛 Known Issues

| Issue                     | Reason                             |
| ------------------------- | ---------------------------------- |
| Single-region forecasting | Dataset limited to Islamabad       |
| No live weather API       | Static historical dataset          |
| Simulated SOC             | No real battery sensor integration |
| Short-term forecasting    | 24-hour sequence window            |

---

# 🔮 Future Work

* Multi-day forecasting
* IoT battery integration
* Reinforcement learning agent
* Smart grid integration
* Cloud deployment
* Mobile application support
* Real-time weather API integration

---

# 👩‍💻 Authors

| Name           | Role      |
| -------------- | --------- |
| Umber Qasim    | Developer |
| Sabahat Fatima | Developer |
| Zainab Shahid  | Developer |

### Supervised By

* Dr. Saria Safdar
* Dr. Irum Matloob

### Institution

Fatima Jinnah Women University
Department of Software Engineering
Rawalpindi, Pakistan

---

# 🤝 Contribution

Contributions and improvements are welcome.

Feel free to fork the repository and submit pull requests.

---

# 📄 License

This project was developed for academic and research purposes only.

---

<div align="center">

### Made with ☀️ using Artificial Intelligence and Deep Learning

</div>
