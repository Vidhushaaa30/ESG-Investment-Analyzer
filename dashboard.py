"""
ESG Investment Intelligence Platform
Bloomberg-style UI Dashboard
Run:
    streamlit run dashboard.py
"""

import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime


# =====================================
# CONFIG
# =====================================

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="ESG Investment Intelligence Platform",
    layout="wide"
)


# =====================================
# CSS (BLOOMBERG STYLE)
# =====================================

st.markdown("""
<style>

html, body, [class*="css"] {
    background-color:#050810;
    color:#c8d8e8;
}

.metric-card{
    background:#080e1c;
    border:1px solid #1a2d45;
    border-radius:8px;
    padding:18px;
}

.metric-title{
    font-size:10px;
    color:#445566;
    letter-spacing:2px;
}

.metric-value{
    font-size:38px;
    font-weight:600;
}

.green{color:#00e5a0;}
.blue{color:#00b4ff;}
.orange{color:#f5a623;}
.purple{color:#a78bfa;}

.section-title{
    font-size:12px;
    color:#445566;
    letter-spacing:3px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# API
# =====================================

def fetch_analysis(ticker):

    r = requests.get(f"{API_URL}/analyze/{ticker.upper()}")

    r.raise_for_status()

    return r.json()


def fetch_multiple(tickers):

    results=[]

    for t in tickers:

        try:
            results.append(fetch_analysis(t))

        except:
            pass

    return results


# =====================================
# CHARTS
# =====================================

def build_esg_gauge(score):

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        gauge={'axis':{'range':[0,100]}}
    ))

    fig.update_layout(height=250)

    return fig


def build_esg_bar(env,soc,gov):

    fig=go.Figure()

    fig.add_bar(
        x=["Environment","Social","Governance"],
        y=[env,soc,gov],
        marker_color=["#00e5a0","#00b4ff","#a78bfa"]
    )

    fig.update_layout(height=250)

    return fig


def build_price_chart(history):

    df=pd.DataFrame(history)

    df["date"]=pd.to_datetime(df["date"])

    fig=go.Figure()

    fig.add_trace(go.Scatter(
        x=df["date"],
        y=df["close"],
        mode="lines"
    ))

    fig.update_layout(height=300)

    return fig


def comparison_radar(data):

    categories=["Environment","Social","Governance","ESG Score"]

    fig=go.Figure()

    for d in data:

        values=[
            d["environment"],
            d["social"],
            d["governance"],
            d["esg_score"]
        ]

        fig.add_trace(go.Scatterpolar(
            r=values+[values[0]],
            theta=categories+[categories[0]],
            fill="toself",
            name=d["ticker"]
        ))

    fig.update_layout(
        polar=dict(radialaxis=dict(range=[0,100])),
        height=350
    )

    return fig


def comparison_bar(data):

    tickers=[d["ticker"] for d in data]

    env=[d["environment"] for d in data]
    soc=[d["social"] for d in data]
    gov=[d["governance"] for d in data]

    fig=go.Figure()

    fig.add_bar(name="Environment",x=tickers,y=env)
    fig.add_bar(name="Social",x=tickers,y=soc)
    fig.add_bar(name="Governance",x=tickers,y=gov)

    fig.update_layout(
        barmode="group",
        height=350
    )

    return fig


# =====================================
# HEADER
# =====================================

now=datetime.now().strftime("%a %b %d %Y %H:%M:%S")

st.markdown(f"""
# ESG INVESTMENT INTELLIGENCE PLATFORM
Real-Time Analytics · ESG Risk · Sustainability Rating

LIVE DATA FEED — {now}
""")


# =====================================
# SEARCH
# =====================================

c1,c2=st.columns([3,1])

with c1:
    ticker=st.text_input("Ticker Symbol","AAPL")

with c2:
    analyze=st.button("Analyze")


# =====================================
# MAIN ANALYSIS
# =====================================

if analyze:

    try:

        data=fetch_analysis(ticker)

        st.markdown("### KEY METRICS")

        m1,m2,m3,m4=st.columns(4)

        with m1:
            st.markdown(f"""
            <div class="metric-card">
            <div class="metric-title">CURRENT PRICE</div>
            <div class="metric-value blue">${data['price']}</div>
            {data['ticker']} · {data['sector']}
            </div>
            """,unsafe_allow_html=True)

        with m2:
            st.markdown(f"""
            <div class="metric-card">
            <div class="metric-title">ESG COMPOSITE SCORE</div>
            <div class="metric-value green">{data['esg_score']}</div>
            ESG Tier
            </div>
            """,unsafe_allow_html=True)

        with m3:
            st.markdown(f"""
            <div class="metric-card">
            <div class="metric-title">ANNUALISED VOLATILITY</div>
            <div class="metric-value orange">{data['volatility']}</div>
            {data['risk_level']}
            </div>
            """,unsafe_allow_html=True)

        with m4:
            st.markdown(f"""
            <div class="metric-card">
            <div class="metric-title">INVESTMENT SCORE</div>
            <div class="metric-value purple">{data['investment_score']}</div>
            {data['rating']}
            </div>
            """,unsafe_allow_html=True)


        st.markdown("### ESG ANALYSIS")

        a1,a2,a3,a4=st.columns([1.2,1.5,1,1])

        with a1:
            st.plotly_chart(
                build_esg_gauge(data["esg_score"]),
                use_container_width=True
            )

        with a2:
            st.plotly_chart(
                build_esg_bar(
                    data["environment"],
                    data["social"],
                    data["governance"]
                ),
                use_container_width=True
            )

        with a3:
            st.subheader("FINANCIAL RISK")
            st.warning(data["risk_level"])

        with a4:
            st.subheader("INVESTMENT RATING")
            st.success(data["rating"])


        st.markdown("### PRICE HISTORY")

        st.plotly_chart(
            build_price_chart(data["historical_prices"]),
            use_container_width=True
        )

    except Exception as e:

        st.error(str(e))


# =====================================
# COMPARISON TOOL
# =====================================

st.markdown("---")

st.markdown("## MULTI-COMPANY ESG COMPARISON")

c1,c2,c3=st.columns(3)

t1=c1.text_input("Company 1","AAPL")
t2=c2.text_input("Company 2","TSLA")
t3=c3.text_input("Company 3","MSFT")

run_compare=st.button("Run Comparison")

if run_compare:

    results=fetch_multiple([t1,t2,t3])

    df=pd.DataFrame(results)

    st.dataframe(
        df[[
            "ticker",
            "sector",
            "price",
            "environment",
            "social",
            "governance",
            "esg_score",
            "rating"
        ]]
    )

    r1,r2=st.columns(2)

    with r1:
        st.plotly_chart(
            comparison_radar(results),
            use_container_width=True
        )

    with r2:
        st.plotly_chart(
            comparison_bar(results),
            use_container_width=True
        )