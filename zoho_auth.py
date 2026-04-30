import requests
import os
from dotenv import load_dotenv

load_dotenv()

ZOHO_REGION = os.getenv("ZOHO_REGION", "com")  # e.g., "com" for US region

# Optional: in-memory cache for access tokens
CURRENT_TOKENS = {"CRM": None, "DESK": None}

def refresh_access_token(client_type="CRM"):
    """
    Refresh the access token for a Zoho client (CRM or DESK)
    using the stored refresh token.
    """
    client_type = client_type.upper()

    if client_type == "CRM":
        client_id = os.getenv("ZOHO_CRM_CLIENT_ID")
        client_secret = os.getenv("ZOHO_CRM_CLIENT_SECRET")
        refresh_token = os.getenv("ZOHO_CRM_REFRESH_TOKEN")
    elif client_type == "DESK":
        client_id = os.getenv("ZOHO_DESK_CLIENT_ID")
        client_secret = os.getenv("ZOHO_DESK_CLIENT_SECRET")
        refresh_token = os.getenv("ZOHO_DESK_REFRESH_TOKEN")
    else:
        raise ValueError(f"Unknown client_type: {client_type}")

    url = f"https://accounts.zoho.{ZOHO_REGION}/oauth/v2/token"
    data = {
        "refresh_token": refresh_token,
        "client_id": client_id,
        "client_secret": client_secret,
        "grant_type": "refresh_token"
    }

    response = requests.post(url, data=data, timeout=10)
    response.raise_for_status()
    access_token = response.json().get("access_token")
    if not access_token:
        raise Exception(f"Failed to refresh access token: {response.json()}")

    CURRENT_TOKENS[client_type] = access_token
    return access_token

def get_access_token(client_type="CRM"):
    """
    Returns a valid access token for the given client type (CRM or DESK).
    Automatically refreshes if not cached.
    """
    client_type = client_type.upper()
    if CURRENT_TOKENS.get(client_type) is None:
        return refresh_access_token(client_type)
    return CURRENT_TOKENS[client_type]

# Optional helper to exchange OAuth authorization code for tokens
def exchange_code_for_token(code, client_id, client_secret, redirect_uri):
    url = f"https://accounts.zoho.{ZOHO_REGION}/oauth/v2/token"
    data = {
        "grant_type": "authorization_code",
        "client_id": client_id,
        "client_secret": client_secret,
        "redirect_uri": redirect_uri,
        "code": code
    }
    r = requests.post(url, data=data, timeout=10)
    r.raise_for_status()
    return r.json()  # contains access_token and refresh_token
