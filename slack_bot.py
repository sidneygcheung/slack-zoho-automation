# existing imports
import os, re
import requests
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

load_dotenv()

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_APP_TOKEN = os.getenv("SLACK_APP_TOKEN")
CRM_API_URL = os.getenv("CRM_API_URL", "http://localhost:5000")

app = App(token=SLACK_BOT_TOKEN)

# -----------------------------
# Handler for CRM leads
# -----------------------------
@app.message(re.compile(r"\b(lead|leads|show leads|show lead)\b", re.I))
def handle_leads_message(message, say):
    user = message.get("user")
    say(f"Okay <@{user}>, I'll fetch leads from the CRM...")

    try:
        r = requests.get(f"{CRM_API_URL}/api/get_leads", timeout=10)
        r.raise_for_status()
        data = r.json()
        leads = data.get("leads", [])
        if leads:
            lines = [f"{l.get('Full_Name')} ({l.get('Email')})" for l in leads]
            say("Here are the first leads:\n" + "\n".join(lines))
        else:
            say("No leads found.")
    except Exception as e:
        say(f"Error contacting CRM bot: {e}")

# -----------------------------
# Handler for Zoho Desk tickets
# -----------------------------
@app.message(re.compile(r"\b(ticket|tickets|desk|helpdesk)\b", re.I))
def handle_desk_message(message, say):
    user = message.get("user")
    say(f"Okay <@{user}>, I'll fetch tickets from Zoho Desk...")

    try:
        r = requests.get(f"{CRM_API_URL}/api/get_tickets", timeout=10)
        r.raise_for_status()
        data = r.json()
        tickets = data.get("tickets", [])
        if tickets:
            lines = [f"{t.get('subject')} ({t.get('status')})" for t in tickets]
            say("Here are the first tickets:\n" + "\n".join(lines))
        else:
            say("No tickets found.")
    except Exception as e:
        say(f"Error contacting Desk bot: {e}")

# -----------------------------
# Run Slack bot in Socket Mode
# -----------------------------
if __name__ == "__main__":
    handler = SocketModeHandler(app, SLACK_APP_TOKEN)
    handler.start()
