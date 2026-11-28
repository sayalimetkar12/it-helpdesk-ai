from fastapi import FastAPI, Header, HTTPException, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
from datetime import datetime
import hashlib
import json
import re

from database import save_conversation
from retrieval import retrieve_article
from security import sanitize_user_input

BASE_DIR = Path(__file__).resolve().parent


def load_json(filename):
    with open(BASE_DIR / filename, "r", encoding="utf-8") as file:
        return json.load(file)


directory = load_json("directory.json")
open_tickets = load_json("open_tickets.json")

app = FastAPI(title="IT Helpdesk AI Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    idempotency_key: str | None = None


class TicketUpdate(BaseModel):
    priority: str | None = None
    status: str | None = None
    assigned_level: str | None = None
    admin_note: str | None = None


def save_tickets():
    with open(BASE_DIR / "open_tickets.json", "w", encoding="utf-8") as file:
        json.dump(open_tickets, file, indent=4)


def classify_priority(message):
    text = message.lower()
    if any(word in text for word in ["spilled", "liquid", "flickering", "smoke", "burning"]):
        return "High"
    if any(word in text for word in ["urgent", "critical", "completely broken", "cannot work"]):
        return "High"
    return "Medium"


def assign_support_level(priority):
    if priority == "Critical":
        return "L3"
    if priority == "High":
        return "L2"
    return "L1"


def create_ticket(user_id, category, priority, summary, idempotency_key=None):
    # Repeated requests with the same key return the original ticket.
    if idempotency_key:
        for existing in open_tickets:
            if existing.get("idempotency_key") == idempotency_key:
                return existing

    ticket_numbers = []
    for existing in open_tickets:
        match = re.search(r"INC-(\d+)", existing.get("ticket_id", ""))
        if match:
            ticket_numbers.append(int(match.group(1)))

    next_number = max(ticket_numbers, default=1042) + 1
    ticket = {
        "ticket_id": f"INC-{next_number}",
        "user_id": user_id,
        "category": category,
        "priority": priority,
        "summary": summary,
        "status": "Open",
        "assigned_level": assign_support_level(priority),
        "idempotency_key": idempotency_key,
        "human_overrides": [],
        "created_at": datetime.now().isoformat(),
    }
    open_tickets.append(ticket)