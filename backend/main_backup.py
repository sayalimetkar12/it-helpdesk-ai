
        ).hexdigest()
        ticket = create_ticket(
            authenticated_user, "Collaboration > Teams", "Medium", cleaned_message, key
        )
        return {
            "user_id": authenticated_user,
            "department": employee["department"],
            "status": "Ticket Raised",
            "ticket_id": ticket["ticket_id"],
            "category": "Collaboration > Teams",
            "priority": "Medium",
            "response": "I couldn't find a suitable knowledge-base article for Teams performance. Your support ticket has been created.",
            "citations": [],
        }

    # Retrieve an answer from the knowledge base.
    articles = retrieve_article(cleaned_message)
    best_article = articles[0] if articles else None
    category = best_article["category"] if best_article else "Other"

    # Avoid duplicate open tickets for the same employee and category.
    if best_article:
        for existing in open_tickets:
            if (
                existing.get("user_id") == authenticated_user
                and existing.get("category") == category
                and existing.get("status", "").lower() == "open"
            ):
                return {
                    "user_id": authenticated_user,
                    "department": employee["department"],
                    "status": "Existing Ticket",
                    "ticket_id": existing["ticket_id"],
                    "category": category,
                    "response": f"You already have an open ticket ({existing['ticket_id']}) for this issue.",
                    "citations": [best_article["id"]],
                }

    # An explicit request to raise a ticket should create one even when an article exists.
    ticket_requested = any(
        phrase in message
        for phrase in ["raise a ticket", "create a ticket", "open a ticket", "need a ticket"]
    )

    if ticket_requested or not best_article:
        priority = classify_priority(cleaned_message)
        key = request.idempotency_key or hashlib.sha256(
            f"{authenticated_user}:{cleaned_message.lower().strip()}".encode("utf-8")
        ).hexdigest()
        ticket = create_ticket(authenticated_user, category, priority, cleaned_message, key)
        return {
            "user_id": authenticated_user,
            "department": employee["department"],
            "status": "Ticket Raised",
            "ticket_id": ticket["ticket_id"],
            "category": category,
            "priority": priority,
            "response": "Your IT support ticket has been created. Our support team will review it.",
            "citations": [best_article["id"]] if best_article else [],
        }

    return {
        "user_id": authenticated_user,
        "department": employee["department"],
        "status": "Answered",
        "category": category,
        "response": best_article["content"],
        "citations": [best_article["id"]],
    }


@app.get("/tickets")
def get_tickets():
    return open_tickets


@app.patch("/tickets/{ticket_id}")
def update_ticket(ticket_id: str, update: TicketUpdate):
    allowed_priorities = ["Low", "Medium", "High", "Critical"]
    allowed_statuses = ["Open", "In Progress", "Resolved"]
    allowed_levels = ["L1", "L2", "L3", "L4"]

    ticket = next((item for item in open_tickets if item.get("ticket_id") == ticket_id), None)
    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    changes = update.model_dump(exclude_none=True)
    if "priority" in changes and changes["priority"] not in allowed_priorities:
        raise HTTPException(status_code=400, detail="Invalid priority")
    if "status" in changes and changes["status"] not in allowed_statuses:
        raise HTTPException(status_code=400, detail="Invalid status")
    if "assigned_level" in changes and changes["assigned_level"] not in allowed_levels:
        raise HTTPException(status_code=400, detail="Invalid support level")

    admin_note = changes.pop("admin_note", None)
    previous_values = {key: ticket.get(key) for key in changes}
    ticket.update(changes)
    audit_entry = {
        "updated_by": "it.admin (demo)",
        "timestamp": datetime.now().isoformat(),
        "previous_values": previous_values,
        "new_values": changes,
        "admin_note": admin_note,
    }
    ticket.setdefault("human_overrides", []).append(audit_entry)
    save_tickets()
    return {"message": "Ticket updated successfully", "ticket": ticket, "audit": audit_entry}

