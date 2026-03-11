"""
esg_scoring.py
--------------
Computes ESG score based on market indicators.
"""

def compute_esg_score(market_data):

    sector = market_data.get("sector", "Unknown")
    volatility = market_data.get("volatility", 0)

    # Environmental score
    if sector in ["Energy", "Oil & Gas"]:
        environment = 35
    elif sector in ["Technology", "Healthcare"]:
        environment = 75
    elif sector in ["Financial Services"]:
        environment = 65
    else:
        environment = 55


    # Social score
    if volatility < 0.25:
        social = 75
    elif volatility < 0.40:
        social = 65
    else:
        social = 55


    # Governance score
    if volatility < 0.30:
        governance = 80
    else:
        governance = 65


    total_esg = round(
        environment * 0.4 +
        social * 0.3 +
        governance * 0.3,
        2
    )

    return {
        "environment": environment,
        "social": social,
        "governance": governance,
        "total_esg": total_esg
    }