# CRM + Desk Slack Integration Bot

A full-stack system that connects Zoho CRM, Zoho Desk, and Slack, allowing users to fetch leads and support tickets directly from Slack or a web interface.

## Features

CRM (Zoho CRM): OAuth authentication, fetch latest leads, send lead data to Slack, and log API activity.  
Desk (Zoho Desk): OAuth authentication and fetch latest support tickets.  
Slack Bot: Responds to messages like "show leads" and "tickets" and returns data from the backend.  
Backend API (Flask): Central server on port 5000 that connects CRM, Desk, and Slack, and handles OAuth token refresh.

## Tech Stack

Python (Flask), Slack Bolt SDK, Zoho CRM API, Zoho Desk API, Requests, and a Node.js (React) frontend in `crum-ui`.

## Project Structure

app.py - Flask backend entry point  
crm_bot.py - Zoho CRM integration  
desk_bot.py - Zoho Desk integration  
slack_bot.py - Slack bot logic  
zoho_auth.py - OAuth token handling  
crum-ui/ - React frontend  
venv/ - Python virtual environment  

## Setup

Clone repo, create virtual environment, install dependencies, and run Flask:
python3 -m venv venv  
source venv/bin/activate  
pip install -r requirements.txt  
python app.py  

Frontend setup:
cd crum-ui  
npm install  
npm start  

## Environment Variables

ZOHO_REGION=com  
ZOHO_CRM_CLIENT_ID=  
ZOHO_CRM_CLIENT_SECRET=  
ZOHO_CRM_REFRESH_TOKEN=  
ZOHO_DESK_CLIENT_ID=  
ZOHO_DESK_CLIENT_SECRET=  
ZOHO_DESK_REFRESH_TOKEN=  
ZOHO_DESK_ORG_ID=  
SLACK_BOT_TOKEN=  
SLACK_APP_TOKEN=  
SLACK_CHANNEL_ID=  
CRM_API_URL=http://localhost:5000  

## Slack Commands

show leads → fetch CRM leads  
tickets or desk → fetch support tickets  

## How It Works

Slack bot listens for messages → calls Flask API → backend fetches Zoho data → response is sent back to Slack in real time.

## Notes

venv, node_modules, and __pycache__ should be ignored in Git.  
OAuth tokens are required from Zoho developer console.  
Backend must be running for Slack bot to function.
