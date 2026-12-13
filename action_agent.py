import json
from llm import chat
from ticket import create_pending

SYSTEM = """You are a quality operations agent. From the inspection result, draft a ticket.
Return ONLY valid JSON with keys:
title (short),
priority (low, medium or high, matching the severity),
assigned_team (Quality, Maintenance or Production),
description (2 to 3 sentences using only facts from the result, no invented details)."""

def draft_ticket(inspection: dict) -> dict | None:
    if not inspection.get("defect_found"):
        return None
    txt = chat([
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"Inspection result: {inspection}"},
    ], max_tokens=300)
    txt = txt.replace("```json", "").replace("```", "").strip()
    t = json.loads(txt)
    t["id"] = create_pending(t["title"], t["priority"], t["assigned_team"], t["description"])
    t["status"] = "pending_approval"
    return t