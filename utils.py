import pandas as pd
from datetime import datetime
import os

CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ticket_logs.csv")


def route_ticket(department: str) -> str:
    routes = {
        "Billing":     "Routed to Billing Queue",
        "Tech":        "Routed to Technical Support",
        "Sales":       "Routed to Sales Team",
        "Retention":   "Routed to Retention Desk",
        "VIP Support": "Routed to VIP Concierge",
        "General":     "Routed to General Support",
    }
    return routes.get(department, "Routed to General Support")


def save_ticket_log(user_input: str, result: dict) -> None:
    row = {
        "timestamp":          datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "user_input":         user_input,
        "category":           result["category"],
        "priority":           result["priority"],
        "sentiment":          result["sentiment"],
        "churn_risk":         result["churn_risk"],
        "revenue_risk":       result["revenue_risk"],
        "customer_persona":   result["customer_persona"],
        "recommended_action": result["recommended_action"],
        "department":         result["department"],
    }
    if os.path.exists(CSV_PATH):
        df = pd.concat([pd.read_csv(CSV_PATH), pd.DataFrame([row])], ignore_index=True)
    else:
        df = pd.DataFrame([row])
    df.to_csv(CSV_PATH, index=False)


def get_kpi_stats() -> dict:
    if not os.path.exists(CSV_PATH):
        return {"total": 0, "high_churn": 0, "high_revenue": 0, "high_priority": 0}
    df = pd.read_csv(CSV_PATH)
    today = datetime.now().strftime("%Y-%m-%d")
    t = df[df["timestamp"].str.startswith(today, na=False)]
    return {
        "total":         len(t),
        "high_churn":    int((t["churn_risk"]   == "High").sum()),
        "high_revenue":  int((t["revenue_risk"] == "High").sum()),
        "high_priority": int((t["priority"]     == "High").sum()),
    }
