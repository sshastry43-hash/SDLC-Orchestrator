# SDLC Orchestrator Project Documentation

## Overview
The SDLC Orchestrator is a prototype web application that orchestrates an end-to-end software delivery lifecycle. It supports a chatbot-style experience for collecting automation ideas, guiding discovery, handling human approvals, managing feedback loops, and preparing for go-live.

## Core capabilities
- Intake of automation ideas from the user
- Business analyst style discovery questions
- Human-in-the-loop approval checkpoints
- Structured clarification questions when more detail is needed
- Requirements and solution-document generation stages
- Test case approval workflow
- Go-live checklist orchestration
- Dashboard-style progress tracking

## Architecture
- Frontend: Flask-rendered web UI with interactive approval and progress components
- Backend: Python Flask application with a workflow orchestrator
- State handling: Server-managed workflow state that tracks approvals, artifacts, feedback, and chat messages
- CI: GitHub Actions workflow for automated test execution

## How to run locally
1. Install dependencies: `pip install -r requirements.txt`
2. Start the app: `python app.py`
3. Open the browser: `http://127.0.0.1:5000/`
4. Run tests: `pytest -q`

## Repository notes
- Source code is stored in the `src` folder.
- UI templates are stored in the `templates` folder.
- CI configuration is stored in `.github/workflows/ci.yml`.

## Future enhancements
- Real AI agent integrations
- Database-backed workflow persistence
- Workflow analytics and reporting
- GitHub issue, PR, and deployment automation
