<div align="center">

```
╔═══════════════════════════════════════════════════════════════╗
║          REAL-TIME ESG INVESTMENT ANALYZER                    ║
║          Financial Analytics · ESG Risk · Sustainability      ║
╚═══════════════════════════════════════════════════════════════╝
```

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.33+-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-00D4AA?style=flat-square)](LICENSE)
[![Code Style](https://img.shields.io/badge/Code_Style-Black-000000?style=flat-square)](https://black.readthedocs.io)
[![Status](https://img.shields.io/badge/Status-Active-00D4AA?style=flat-square)]()

**A modular Python fintech platform for real-time ESG scoring, financial risk analysis,
and investment sustainability rating — built for analysts, researchers, and developers.**

[Overview](#-overview) · [Features](#-features) · [Architecture](#-system-architecture) · [Tech Stack](#-tech-stack) · [Installation](#-installation) · [Usage](#-usage) · [Output](#-example-output) · [Roadmap](#-future-improvements)

</div>

---

## 📌 Overview

The **Real-Time ESG Investment Analyzer** is an institutional-grade financial analytics platform that bridges the gap between traditional financial risk assessment and Environmental, Social, and Governance (ESG) sustainability metrics.

Designed for quantitative analysts, portfolio managers, and sustainable finance researchers, the platform ingests live market data, applies a multi-dimensional ESG scoring framework, and synthesises both signals into a single **Investment Sustainability Rating (ISR)** — delivered through a REST API and an interactive Bloomberg-style analytics dashboard.

> **Why ESG?**
> ESG factors are now central to institutional investment decisions. Over $35 trillion in assets globally are managed under ESG mandates. This platform provides the analytical infrastructure to evaluate both financial performance and sustainability posture — side by side, in real time.

---

## ✨ Features

| Category | Capability |
|---|---|
| **Market Data** | Real-time price quotes and 1-year OHLCV history via Yahoo Finance |
| **ESG Scoring** | Deterministic Environmental, Social, and Governance sub-scores with sector-calibrated profiles (11 GICS sectors) |
| **Risk Analysis** | Annualised volatility (σ), Value at Risk methodology, and three-tier risk classification |
| **Investment Rating** | Blended Investment Sustainability Rating fusing ESG quality and financial risk |
| **REST API** | Production FastAPI with OpenAPI/Swagger documentation, typed schemas, CORS, and request timing headers |
| **Analytics Dashboard** | Bloomberg-terminal-style Streamlit UI with Plotly gauges, radar charts, and time-series overlays |
| **CLI Report** | Standalone terminal report with ANSI colour formatting — no API server required |
| **Comparison Tool** | Side-by-side ESG radar and grouped bar analysis for up to 3 companies simultaneously |

---

## 🏗 System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                           │
│  ┌──────────────────────────┐   ┌───────────────────────────┐  │
│  │   Streamlit Dashboard    │   │    CLI Report Tool        │  │
│  │   dashboard.py :8501     │   │    test_analysis.py       │  │
│  └────────────┬─────────────┘   └─────────────┬─────────────┘  │
└───────────────┼─────────────────────────────────┼───────────────┘
                │ HTTP                            │ Direct Import
┌───────────────▼─────────────────────────────────────────────────┐
│                      API LAYER                                  │
│              FastAPI Application  main.py :8000                 │
│   GET /analyze/{ticker}  ·  GET /health  ·  OpenAPI /docs       │
└──────────────────────────────┬──────────────────────────────────┘
                               │ Function Calls
┌──────────────────────────────▼──────────────────────────────────┐
│                    CORE BUSINESS LOGIC                          │
│  ┌─────────────────┐  ┌──────────────────┐  ┌───────────────┐  │
│  │  market_data.py │  │  risk_analysis.py│  │investment_    │  │
│  │  DataFetcher    │  │  RiskAnalyzer    │  │rating.py      │  │
│  │  OHLCV History  │  │  Volatility σ    │  │ISR Generator  │  │
│  └────────┬────────┘  └────────┬─────────┘  └───────┬───────┘  │
│           │                   │                     │           │
│  ┌────────▼───────────────────▼─────────────────────▼────────┐  │
│  │           ESG Simulation Engine  (in main.py)             │  │
│  │     Sector Profiles · Ticker Seed · E / S / G Scores      │  │
│  └───────────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────────┘
                               │ yfinance API
┌──────────────────────────────▼──────────────────────────────────┐
│                  EXTERNAL DATA SOURCES                          │
│          Yahoo Finance  ·  OHLCV Price Series  ·  Metadata      │
└─────────────────────────────────────────────────────────────────┘
```

### Data Flow

```
Ticker Symbol
    │
    ├─► market_data.get_market_data()
    │       └─► yfinance → price, sector, 252 days OHLCV
    │
    ├─► simulate_esg_scores()
    │       └─► sector profile + ticker seed → E / S / G (0-100)
    │
    ├─► compute_esg_composite()
    │       └─► weighted avg (E×40% + S×30% + G×30%)
    │
    ├─► risk_analysis.analyse_risk()
    │       └─► log returns → σ_annual → LOW / MEDIUM / HIGH
    │
    └─► investment_rating.generate_investment_rating()
            └─► (ESG tier × Risk level) matrix → ISR + score
```

### ESG Decision Matrix

| ESG Tier | Risk Level | Rating |
|---|---|---|
| HIGH (≥70) | LOW | ▲ **High Sustainability** |
| HIGH (≥70) | MEDIUM | ◆ Sustainable Growth |
| MEDIUM (40–69) | LOW | ◆ Sustainable Growth |
| MEDIUM (40–69) | MEDIUM | ◆ Sustainable Growth |
| MEDIUM (40–69) | HIGH | ▼ High Risk |
| LOW (<40) | any | ▼ **High Risk** |
| any | HIGH | ▼ **High Risk** |

---

## 🛠 Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Language** | Python 3.11+ | Core runtime |
| **API Framework** | FastAPI 0.110+ | REST endpoints, OpenAPI schema |
| **Dashboard** | Streamlit 1.33+ | Interactive analytics UI |
| **Data Validation** | Pydantic v2 | Request/response schema enforcement |
| **Market Data** | yfinance | Real-time & historical price ingestion |
| **Numerical Computing** | NumPy, Pandas | Returns, volatility, data manipulation |
| **Visualisation** | Plotly | Gauge charts, radar, time-series |
| **HTTP Client** | Requests | Dashboard → API communication |
| **Server** | Uvicorn | ASGI server for FastAPI |

---

## ⚙ Installation

### Prerequisites

- Python 3.11 or higher
- `pip` package manager
- Internet access (for Yahoo Finance data)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/esg-investment-analyzer.git
cd esg-investment-analyzer
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**`requirements.txt`**
```
fastapi>=0.110.0
uvicorn[standard]>=0.29.0
streamlit>=1.33.0
yfinance>=0.2.38
pandas>=2.2.0
numpy>=1.26.0
plotly>=5.20.0
pydantic>=2.6.0
pydantic-settings>=2.2.0
requests>=2.31.0
```

### 4. Project Structure

```
esg-investment-analyzer/
├── main.py               ← FastAPI application (port 8000)
├── dashboard.py          ← Streamlit dashboard (port 8501)
├── market_data.py        ← Market data ingestion module
├── risk_analysis.py      ← Financial risk engine
├── investment_rating.py  ← Investment rating generator
├── test_analysis.py      ← CLI report tool
├── requirements.txt
└── README.md
```

---

## 🚀 Usage

### Start the API Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **Endpoint:** `http://localhost:8000/analyze/{ticker}`
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

### Start the Dashboard

In a second terminal (with the virtual environment activated):

```bash
streamlit run dashboard.py
```

Dashboard available at: `http://localhost:8501`

### Run the CLI Report (no server required)

```bash
# Single ticker
python test_analysis.py AAPL

# Multiple tickers — batch report
python test_analysis.py TSLA MSFT NVDA AMZN
```

### Call the API Directly

```bash
# Single ticker analysis
curl http://localhost:8000/analyze/AAPL

# With pretty-printing
curl http://localhost:8000/analyze/TSLA | python -m json.tool

# Health check
curl http://localhost:8000/health
```

**Sample API Response:**
```json
{
  "ticker": "AAPL",
  "price": 189.40,
  "sector": "Technology",
  "environment": 71.34,
  "social": 74.82,
  "governance": 83.56,
  "esg_score": 75.83,
  "volatility": 0.2312,
  "risk_level": "MEDIUM",
  "investment_score": 69,
  "rating": "Sustainable Growth"
}
```

---

## 📊 Example Output

### CLI Investment Report

```
══════════════════════════════════════════════════════════════
  ◈  INVESTMENT ANALYSIS REPORT  —  AAPL
  Tuesday January 14, 2025  09:34:21
══════════════════════════════════════════════════════════════

  COMPANY OVERVIEW

  Ticker                  AAPL
  Sector                  Technology
  Current Price           $189.40
  52-Week High            $198.23
  52-Week Low             $164.08
  1Y Price Change         +14.82%
  History Window          252 trading days

  ──────────────────────────────────────────────────────────

  ESG ANALYSIS

  ESG Tier                HIGH

  Environment    ████████████████░░░░░░░░   71.3
  Social         █████████████████░░░░░░░   74.8
  Governance     ███████████████████░░░░░   83.6

  Composite ESG  █████████████████░░░░░░░   75.8
                 Weights: E=40%  S=30%  G=30%

  ──────────────────────────────────────────────────────────

  FINANCIAL RISK ANALYSIS

  Annualised Volatility   0.2312  (σ)
  Risk Classification     –  MEDIUM

  Risk Meter  ████████████████░░░░░░░░░░
              LOW  |  MEDIUM  |  HIGH

  ──────────────────────────────────────────────────────────

  INVESTMENT SUSTAINABILITY RATING

  Investment Score  ████████████████░░░░░░░░   69.0

              ◆  SUSTAINABLE GROWTH  ◆

  Balanced ESG profile with moderate risk — solid candidate
  for growth-oriented strategies.

══════════════════════════════════════════════════════════════
  ⚠  For educational purposes only. Not financial advice.
══════════════════════════════════════════════════════════════
```

### Dashboard Panels

```
┌─ KEY METRICS ────────────────────────────────────────────────┐
│  $189.40        75.8          0.2312         69              │
│  CURRENT PRICE  ESG SCORE     VOLATILITY     INV. SCORE      │
└──────────────────────────────────────────────────────────────┘

┌─ ESG GAUGE ──┬─ ESG BREAKDOWN ──┬─ RISK BADGE ─┬─ RATING ──┐
│  Plotly      │  Bar: E/S/G      │  ── MEDIUM ─  │  ◆ 69     │
│  Gauge 75.8  │  scores vs 100   │  Risk Meter   │  Sust.    │
│              │                  │               │  Growth   │
└──────────────┴──────────────────┴───────────────┴───────────┘

┌─ PRICE HISTORY — 1 YEAR ─────────────────────────────────────┐
│  1Y Return: +14.82%   52W High: $198.23   52W Low: $164.08   │
│  [Line chart with 20-day MA overlay]                         │
└──────────────────────────────────────────────────────────────┘

┌─ MULTI-COMPANY COMPARISON ───────────────────────────────────┐
│  AAPL vs TSLA vs MSFT                                        │
│  [Radar chart — ESG dimensions]  [Grouped bar — scores]      │
└──────────────────────────────────────────────────────────────┘
```

---

## 🔬 Methodology Notes

### Volatility Calculation
Annualised volatility is computed using daily log returns (`ln(Pₜ/Pₜ₋₁)`) with a sample standard deviation (`ddof=1`) scaled by `√252` — the NYSE trading day convention. Log returns are preferred over simple returns for their time-additive and symmetric properties.

### ESG Simulation
Real-time ESG data requires paid providers (MSCI, Sustainalytics, Refinitiv). This platform uses a **ticker-seeded deterministic simulation** anchored to 11 GICS sector base profiles. This ensures scores are stable within a session, vary meaningfully by sector, and are fully reproducible for testing. In production, replace `simulate_esg_scores()` with a live ESG data feed.

### Investment Score Formula
```
investment_score = (esg_score × 0.60) + (risk_factor × 0.40)

risk_factor:  LOW → 100  |  MEDIUM → 60  |  HIGH → 20
```

---

## 🚧 Future Improvements

### Data & Coverage
- [ ] **Live ESG Data Integration** — Connect to MSCI ESG API, Sustainalytics, or Refinitiv for real institutional ESG scores
- [ ] **Extended Universe** — Support for ETFs, fixed income, and sovereign bond ESG ratings
- [ ] **Alternative Data Sources** — News sentiment, social media ESG signal extraction via NLP

### Analytics Engine
- [ ] **Portfolio-Level Analysis** — Aggregate ESG scoring and risk across multi-asset portfolios
- [ ] **Factor Decomposition** — Fama-French factor attribution alongside ESG scoring
- [ ] **Monte Carlo Simulation** — Forward-looking return distributions under ESG constraint scenarios
- [ ] **Correlation Matrix** — ESG score vs. financial performance correlation analysis over rolling windows

### Platform & Infrastructure
- [ ] **Database Layer** — PostgreSQL persistence for historical ESG score tracking and audit trail
- [ ] **Caching Layer** — Redis integration for high-throughput API response caching
- [ ] **Async Pipeline** — Full async/await throughout the core pipeline for concurrent multi-ticker analysis
- [ ] **Docker Compose** — Containerised deployment with one-command stack spin-up
- [ ] **CI/CD Pipeline** — GitHub Actions with automated test, lint, and deployment workflows

### Reporting
- [ ] **PDF Report Export** — Institutional-grade one-page investment summary export
- [ ] **ESG Screener** — Bulk ticker screening with configurable ESG threshold filters
- [ ] **Watchlist & Alerts** — Persist ticker watchlists with threshold-based email/Slack notifications

---

## 📂 Module Reference

| File | Description | Public API |
|---|---|---|
| `market_data.py` | Fetches and normalises market data via yfinance | `get_market_data(ticker)` |
| `risk_analysis.py` | Computes log returns, volatility, and risk tier | `analyse_risk(prices)` |
| `investment_rating.py` | Fuses ESG score and risk into an ISR | `generate_investment_rating(esg_score, risk_level)` |
| `main.py` | FastAPI app — orchestrates all modules | `GET /analyze/{ticker}` |
| `dashboard.py` | Streamlit analytics dashboard | `streamlit run dashboard.py` |
| `test_analysis.py` | Standalone CLI report — no API required | `python test_analysis.py TICKER` |

---

## ⚠ Disclaimer

This platform is developed **for educational and research purposes only**. ESG scores are simulated using deterministic models and do not represent real assessments from any ESG rating agency. Market data is sourced from Yahoo Finance and may be delayed. Nothing in this platform constitutes financial, investment, or legal advice. Always conduct independent due diligence before making investment decisions.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Real-Time ESG Investment Analyzer**

*Built for sustainable finance research · Powered by Python*

</div>
