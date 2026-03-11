# ESG Investment Intelligence Platform

A **fintech analytics platform** that evaluates publicly traded companies using **Environmental, Social, and Governance (ESG)** metrics combined with **financial risk analysis**.

The system retrieves **real-time market data**, calculates ESG scores, evaluates volatility risk, and generates an **Investment Sustainability Rating** through a modular analytics pipeline.

---

## Overview

The ESG Investment Intelligence Platform provides a **data-driven framework** for assessing investment sustainability.

The system integrates:

* Real-time stock market data
* ESG scoring models
* Financial volatility analysis
* Investment sustainability rating
* Interactive analytics dashboard

It is built as a **full-stack Python application** using a **FastAPI backend** and a **Streamlit analytics dashboard**.

---

## Architecture

The platform follows a modular analytics pipeline:

```
Market Data → ESG Scoring → Risk Analysis → Investment Rating → Dashboard
```

### Backend

* FastAPI REST API
* Modular financial analysis engine
* Real-time stock market integration

### Frontend

* Streamlit dashboard
* Plotly interactive visualizations
* Multi-company ESG comparison tools

---

## Features

### Real-Time Market Data

* Fetches stock data using Yahoo Finance
* Retrieves price, sector, and historical price data

### ESG Scoring Model

* Calculates Environmental, Social, and Governance scores
* Generates a weighted ESG composite score

### Risk Analysis

* Computes annualized volatility
* Classifies financial risk level

### Investment Rating

* Combines ESG score with financial risk
* Produces an investment sustainability rating

### Interactive Dashboard

* Bloomberg-style dark analytics interface
* ESG breakdown visualization
* Historical price chart
* Multi-company ESG comparison

---

## Technology Stack

### Backend

* Python
* FastAPI
* Pydantic

### Data Processing

* NumPy
* Pandas
* yfinance

### Frontend

* Streamlit
* Plotly

---

## Project Structure

```
ESG-Investment-Analyzer
│
├── main.py
├── market_data.py
├── esg_scoring.py
├── risk_analysis.py
├── investment_rating.py
├── dashboard.py
│
├── requirements.txt
└── README.md
```

### Key Modules

| Module                 | Description                                  |
| ---------------------- | -------------------------------------------- |
| `main.py`              | FastAPI backend and analytics pipeline       |
| `market_data.py`       | Fetches real-time and historical market data |
| `esg_scoring.py`       | Calculates ESG metrics                       |
| `risk_analysis.py`     | Performs volatility and risk classification  |
| `investment_rating.py` | Generates sustainability rating              |
| `dashboard.py`         | Interactive analytics dashboard              |

---

## Installation

### Clone the repository

```
git clone https://github.com/Vidhushaaa30/ESG-Investment-Analyzer.git
cd ESG-Investment-Analyzer
```

### Install dependencies

```
pip install -r requirements.txt
```

---

## Running the Application

### Start the backend API

```
python -m uvicorn main:app --reload --port 8000
```

API documentation will be available at:

```
http://localhost:8000/docs
```

---

### Launch the dashboard

In a separate terminal:

```
streamlit run dashboard.py
```

Dashboard will open at:

```
http://localhost:8501
```

---

## Example API Request

```
GET /analyze/AAPL
```

Example response:

```json
{
  "ticker": "AAPL",
  "price": 261.18,
  "sector": "Technology",
  "environment": 70,
  "social": 65,
  "governance": 65,
  "esg_score": 69,
  "volatility": 0.316,
  "risk_level": "MEDIUM",
  "investment_score": 65,
  "rating": "Sustainable Growth"
}
```

---

## Dashboard Capabilities

The analytics dashboard provides:

* ESG score visualization
* ESG sub-score breakdown
* Historical price trends
* Financial risk classification
* Investment sustainability rating
* Multi-company ESG comparison

---

## Future Improvements

Possible extensions for the platform include:

* Integration with external ESG datasets
* Portfolio-level ESG optimization
* Machine learning based ESG prediction
* Cloud deployment
* Authentication and user portfolios

---

## Author

**Vidhusha**

Computer Science Engineering – Artificial Intelligence & Machine Learning

GitHub
https://github.com/Vidhushaaa30

---

## License

This project is provided for **educational and research purposes**.

