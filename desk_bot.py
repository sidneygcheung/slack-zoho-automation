from flask import Blueprint, jsonify, request
import requests
import os
from zoho_auth import get_access_token, exchange_code_for_token

desk_bp = Blueprint("desk", __name__)

# ---------------------
# Desk OAuth callback
# ---------------------
@desk_bp.route("/oauth/desk/callback")
def oauth_desk_callback():
    code = request.args.get("code")
    if not code:
        return "Missing code", 400

    tokens = exchange_code_for_token(
        code,
        os.getenv("ZOHO_DESK_CLIENT_ID"),
        os.getenv("ZOHO_DESK_CLIENT_SECRET"),
        "http://localhost:5000/oauth/desk/callback"
    )

    print("Desk Refresh Token:", tokens.get("refresh_token"))
    print("Desk Access Token:", tokens.get("access_token"))

    return "Desk OAuth successful"

# ---------------------
# Fetch first 5 tickets
# ---------------------
@desk_bp.route("/api/get_tickets")
def get_tickets():
    try:
        token = get_access_token("DESK")
        headers = {
            "Authorization": f"Zoho-oauthtoken {token}",
            "orgId": os.getenv("ZOHO_DESK_ORG_ID")
        }

        r = requests.get(
            "https://desk.zoho.com/api/v1/tickets?limit=5",
            headers=headers,
            timeout=10
        )
        r.raise_for_status()

        tickets = r.json().get("data", [])
        simple = [
            {
                "id": t.get("id"),
                "subject": t.get("subject"),
                "status": t.get("status")
            }
            for t in tickets
        ]

        return jsonify({"tickets": simple})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
