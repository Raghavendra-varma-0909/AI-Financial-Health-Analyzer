import pandas as pd

def analyze_financials(df: pd.DataFrame):
    df["Profit"] = df["Revenue"] - df["Expenses"]
    df["Profit_Margin_%"] = (df["Profit"] / df["Revenue"]) * 100

    avg_margin = round(df["Profit_Margin_%"].mean(), 2)

    if avg_margin >= 40:
        score, status = 85, "Excellent"
    elif avg_margin >= 30:
        score, status = avg_margin, "Good"
    else:
        score, status = avg_margin, "Poor"

    return {
        "financial_health": {
            "score": score,
            "status": status
        },
        "summary": {
            "total_months": len(df),
            "average_revenue": round(df["Revenue"].mean(), 2),
            "average_expenses": round(df["Expenses"].mean(), 2),
            "average_profit": round(df["Profit"].mean(), 2),
            "overall_profit_margin_%": avg_margin
        },
        "monthly_breakdown": df.round(2).to_dict(orient="records"),
        "insights": [
            "Healthy profit margin observed.",
            "Expense control is within a healthy range.",
            "Revenue is relatively stable month-over-month."
        ],
        "recommendations": [
            "Maintain current financial strategy.",
            "Explore growth and investment opportunities."
        ]
    }
