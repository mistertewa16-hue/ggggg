from flask import Flask, jsonify, render_template, request
from datetime import datetime

app = Flask(__name__)

PLANS = [
    {
        "id": "starter",
        "name": "Starter",
        "price_monthly": 29,
        "message_limit": 1_000,
        "recoveries_tracked": 500,
        "best_for": "new stores validating recovery flows",
    },
    {
        "id": "growth",
        "name": "Growth",
        "price_monthly": 99,
        "message_limit": 10_000,
        "recoveries_tracked": 3_000,
        "best_for": "scaling brands optimizing conversion",
    },
    {
        "id": "scale",
        "name": "Scale",
        "price_monthly": 299,
        "message_limit": 50_000,
        "recoveries_tracked": 15_000,
        "best_for": "high-volume stores and agencies",
    },
]

WAITLIST = []


@app.get("/")
def home():
    return render_template("index.html", plans=PLANS)


@app.get("/dashboard")
def dashboard():
    # Placeholder KPI cards for SaaS dashboard UI
    kpis = {
        "recovered_revenue": 12840,
        "recovery_rate": 11.8,
        "messages_sent": 6421,
        "avg_order_lift": 7.4,
    }
    return render_template("dashboard.html", kpis=kpis, plans=PLANS)


@app.get("/api/plans")
def get_plans():
    return jsonify({"plans": PLANS})


@app.post("/api/waitlist")
def waitlist_signup():
    payload = request.get_json(silent=True) or {}
    email = (payload.get("email") or "").strip().lower()

    if not email or "@" not in email:
        return jsonify({"error": "valid email required"}), 400

    record = {"email": email, "created_at": datetime.utcnow().isoformat()}
    WAITLIST.append(record)

    return jsonify(
        {
            "message": "You are on the waitlist!",
            "email": email,
            "position": len(WAITLIST),
        }
    )


if __name__ == "__main__":
    app.run(debug=True, port=8000)
