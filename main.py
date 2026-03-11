"""
main.py
-------
FastAPI application for the Real-Time ESG Investment Analyzer.
"""

from __future__ import annotations

import logging
import time
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

# Internal modules
from market_data import get_market_data
from esg_scoring import compute_esg_score
from risk_analysis import analyse_risk
from investment_rating import generate_investment_rating


# --------------------------------------------------
# Logging
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# Response Models
# --------------------------------------------------

class AnalysisResponse(BaseModel):

    ticker: str
    price: float
    sector: str

    environment: float
    social: float
    governance: float
    esg_score: float

    volatility: float
    risk_level: str

    investment_score: int
    rating: str
    historical_prices: list

class ErrorResponse(BaseModel):

    detail: str
    code: int


# --------------------------------------------------
# App lifecycle
# --------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("ESG Investment Analyzer API starting")
    yield
    logger.info("ESG Investment Analyzer API shutting down")


# --------------------------------------------------
# FastAPI app
# --------------------------------------------------

app = FastAPI(
    title="Real-Time ESG Investment Analyzer",
    version="1.0.0",
    lifespan=lifespan,
)


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)


# --------------------------------------------------
# Middleware
# --------------------------------------------------

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):

    start = time.perf_counter()
    response = await call_next(request)

    response.headers["X-Process-Time"] = f"{time.perf_counter() - start:.4f}s"

    return response


# --------------------------------------------------
# Routes
# --------------------------------------------------

@app.get("/", include_in_schema=False)
async def root():

    return {
        "service": "ESG Investment Analyzer",
        "status": "healthy"
    }


@app.get(
    "/analyze/{ticker}",
    response_model=AnalysisResponse,
)
async def analyze_ticker(

    ticker: Annotated[
        str,
        Path(
            description="Stock ticker e.g. AAPL, TSLA",
            min_length=1,
            max_length=10
        )
    ],

    period: Annotated[
        str,
        Query(description="Historical period")
    ] = "1y",

):

    ticker = ticker.upper()

    logger.info("Starting analysis for %s", ticker)

    # --------------------------------------------------
    # Step 1 — Market Data
    # --------------------------------------------------

    try:

        market = get_market_data(ticker)

    except ValueError:

        raise HTTPException(
            status_code=404,
            detail=f"No market data found for '{ticker}'"
        )

    price = market["price"]
    sector = market["sector"]
    history = market["historical_prices"]


    # --------------------------------------------------
    # Step 2 — ESG Calculation
    # --------------------------------------------------

    esg = compute_esg_score(market)

    esg_score = esg["total_esg"]

    logger.info(
        "ESG  E=%.1f  S=%.1f  G=%.1f  composite=%.1f",
        esg["environment"],
        esg["social"],
        esg["governance"],
        esg_score,
    )


    # --------------------------------------------------
    # Step 3 — Risk Analysis
    # --------------------------------------------------

    close_prices = [day["close"] for day in history]

    risk = analyse_risk(close_prices)

    logger.info(
        "Risk volatility=%.4f risk_level=%s",
        risk["volatility"],
        risk["risk_level"],
    )


    # --------------------------------------------------
    # Step 4 — Investment Rating
    # --------------------------------------------------

    rating_result = generate_investment_rating(
        esg_score=esg_score,
        risk_level=risk["risk_level"]
    )

    logger.info(
        "Rating score=%d label=%s",
        rating_result["investment_score"],
        rating_result["rating"],
    )


    # --------------------------------------------------
    # Final Response
    # --------------------------------------------------

    return AnalysisResponse(
    ticker=ticker,
    price=price,
    sector=sector,

    environment=esg["environment"],
    social=esg["social"],
    governance=esg["governance"],
    esg_score=esg_score,

    volatility=risk["volatility"],
    risk_level=risk["risk_level"],

    investment_score=rating_result["investment_score"],
    rating=rating_result["rating"],

    historical_prices=history
)