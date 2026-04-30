from flask import Blueprint, jsonify, request
import requests
import os
from datetime import datetime, timezone
from zoho_auth import get_access_token, exchange_code_for_token

crm_bp = Blueprint("crm", __name__)

LOGS = []

def log(entry):
    LOGS.append({"ts": datetime.now(timezone.utc).isoformat(), **entry})

# ---------------------
# CRM OAuth callback
# ---------------------
@crm_bp.route("/oauth/crm/callback")
def oauth_crm_callback():
    code = request.args.get("code")
    if not code:
        return "Missing code", 400

    tokens = exchange_code_for_token(
        code,
        os.getenv("ZOHO_CRM_CLIENT_ID"),
        os.getenv("ZOHO_CRM_CLIENT_SECRET"),
        "http://localhost:5000/oauth/crm/callback"
    )

    print("CRM Refresh Token:", tokens.get("refresh_token"))
    print("CRM Access Token:", tokens.get("access_token"))

    return "CRM OAuth successful"

# ---------------------
# Fetch first 5 leads
# ---------------------
@crm_bp.route("/api/get_leads")
def get_leads():
    try:
        token = get_access_token("CRM")
        headers = {"Authorization": f"Zoho-oauthtoken {token}"}

        r = requests.get(
            "https://www.zohoapis.com/crm/v2/Leads?per_page=5",
            headers=headers,
            timeout=10
        )
        r.raise_for_status()

        leads = r.json().get("data", [])
        simple = [
            {
                "id": l.get("id"),
                "Full_Name": l.get("Full_Name", "Unknown"),
                "Email": l.get("Email", "")
            }
            for l in leads
        ]

        log({"source": "crm", "event": "get_leads", "count": len(simple)})
        return jsonify({"leads": simple})

    except Exception as e:
        log({"source": "crm", "event": "error", "details": str(e)})
        return jsonify({"error": str(e)}), 500

# ---------------------
# Send lead to Slack
# ---------------------
@crm_bp.route("/api/send_to_slack", methods=["POST"])
def send_to_slack():
    data = request.json or {}
    name = data.get("Full_Name", "Unknown")
    email = data.get("Email", "No email")

    slack_url = "https://slack.com/api/chat.postMessage"
    headers = {
        "Authorization": f"Bearer {os.getenv('SLACK_BOT_TOKEN')}",
        "Content-Type": "application/json"
    }

    message = f"New lead: {name} — {email}"

    r = requests.post(
        slack_url,
        headers=headers,
        json={
            "channel": os.getenv("SLACK_CHANNEL_ID"),
            "text": message
        }
    )

    return jsonify(r.json())

# ---------------------
# Logs
# ---------------------
@crm_bp.route("/api/logs")
def get_logs():
    return jsonify(LOGS)
