# SDLC Orchestrator Engine

This project now implements a full web app experience for an orchestrator-controlled SDLC engine with:

- a chatbot-style UI for the automation idea intake
- approval screens and human-in-the-loop checkpoints
- feedback loops for rework and refinement
- BRD/PRD/PDD and SDD/TRD generation stages
- development planning and solution approval
- unit and UAT test case generation
- go-live checklist orchestration
- project management dashboarding
- GitHub Actions CI automation

## Quick start

1. Install Python dependencies:
   - `pip install -r requirements.txt`
2. Run the application:
   - `python app.py`
3. Open the app in your browser:
   - `http://127.0.0.1:5000/`
4. Run tests:
   - `python -m pytest -q`

## GitHub integration

- GitHub Actions workflow is defined in [.github/workflows/ci.yml](.github/workflows/ci.yml)
- Setup notes are available in [docs/github-setup.md](docs/github-setup.md)
