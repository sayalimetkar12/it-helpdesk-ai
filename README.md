# IT Helpdesk AI Assistant

An AI-assisted IT Helpdesk application designed to automate employee support, retrieve knowledge-base solutions, manage support tickets, and enforce security policies.

## Overview

The IT Helpdesk AI Assistant helps employees resolve common IT issues through a conversational interface. It retrieves relevant knowledge-base articles, provides contextual responses, and supports ticket creation and management.

## Key Features

- **Knowledge Base Retrieval:** TF-IDF-based document retrieval with cosine similarity.
- **Conversational Support:** Employee-facing chat interface for IT issue resolution.
- **Ticket Management:** Automated ticket creation and ticket status management.
- **Security & Privacy:** Sensitive information masking and prompt-injection detection.
- **Duplicate Prevention:** Idempotency support to reduce duplicate ticket creation.
- **Conversation Logging:** SQLite-based conversation persistence.
- **Admin Dashboard:** View and manage support tickets.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript, React |
| Backend | Python, FastAPI |
| Retrieval | TF-IDF, Cosine Similarity |
| Database | SQLite |
| Data Storage | JSON |
| API | REST |

## Project Structure

```text
it-helpdesk-ai/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── retrieval.py
│   ├── security.py
│   ├── config.json
│   ├── directory.json
│   ├── knowledge_base.json
│   ├── open_tickets.json
│   └── test_security.py
│
├── frontend/
│   ├── index.html
│   ├── package.json
│   └── src/
│
├── .gitignore
└── README.md
```

## Architecture

1. Employee submits an IT issue through the dashboard.
2. Frontend sends the request to the FastAPI backend.
3. Security layer checks for sensitive information and unsafe instructions.
4. Retrieval module searches the knowledge base for relevant information.
5. Backend generates a response and provides relevant knowledge-base references.
6. If required, a support ticket is created and stored.
7. Conversation details are logged for traceability.

## Setup and Execution

### 1. Backend Setup

```bash
cd backend
py -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn pydantic scikit-learn
```

Start the backend:

```bash
py -m uvicorn main:app --reload
```

Backend URL: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 2. Frontend Setup

Open `frontend/index.html` in your browser.

Ensure the backend is running for API connectivity.

## Security Considerations

- Sensitive information is masked before conversation logging.
- Unauthorized account operations are restricted.
- Prompt-injection attempts are detected.
- Unsafe instructions retrieved from knowledge-base content should not be executed.
- Ticket creation supports idempotency to reduce duplicate requests.

## Limitations

- Knowledge-base coverage determines retrieval quality.
- The current implementation uses local knowledge-base retrieval rather than relying on a hosted LLM.
- SQLite and local JSON storage are intended for an assessment prototype, not large-scale production deployment.
- Further improvements can include advanced LLM integration, role-based authentication, and production database deployment.

## Future Enhancements

- LLM-powered response generation.
- Multilingual employee support.
- Advanced ticket prioritization and escalation.
- Analytics and reporting dashboard.
- Enterprise authentication and authorization.

---

**Project:** IT Helpdesk AI Assistant  
**Track:** AI Engineering  
**Purpose:** Automated employee IT support and ticket management.
