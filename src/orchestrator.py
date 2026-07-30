from __future__ import annotations

from copy import deepcopy
from typing import Any


class SDLCOrchestrator:
    def __init__(self) -> None:
        self.state: dict[str, Any] = {}

    def start_workflow(self, idea: str) -> dict[str, Any]:
        self.state = {
            "idea": idea,
            "status": "business_analysis",
            "business_questions": [
                "What is the process you want to automate?",
                "Which applications and systems are involved?",
                "Who are the main users and approvers?",
            ],
            "artifacts": [],
            "feedback_log": [],
        }
        return deepcopy(self.state)

    def confirm_business_context(self, state: dict[str, Any], feedback: str) -> dict[str, Any]:
        if feedback.strip().lower() in {"confirmed", "approved", "yes"}:
            state["status"] = "requirements_ready"
            state["artifacts"] = ["BRD", "PRD", "PDD", "development_plan"]
            state["feedback_log"].append({"type": "business_context", "message": "Business context confirmed"})
            return state

        state["status"] = "business_analysis"
        state["feedback_log"].append({"type": "business_context", "message": feedback})
        return state

    def approve_solution_design(self, state: dict[str, Any], decision: str) -> dict[str, Any]:
        if decision.strip().lower() in {"approved", "yes", "confirmed"}:
            state["status"] = "solution_design_confirmed"
            state["artifacts"] += ["SDD", "TRD"]
            state["feedback_log"].append({"type": "solution_design", "message": "Solution design approved"})
            return state

        state["status"] = "solution_design_review"
        state["feedback_log"].append({"type": "solution_design", "message": decision})
        return state

    def confirm_test_cases(self, state: dict[str, Any], decision: str) -> dict[str, Any]:
        if decision.strip().lower() in {"approved", "yes", "confirmed"}:
            state["status"] = "test_cases_confirmed"
            state["artifacts"] += ["unit_test_cases", "uat_test_cases"]
            state["feedback_log"].append({"type": "testing", "message": "Test cases approved"})
            return state

        state["status"] = "test_cases_review"
        state["feedback_log"].append({"type": "testing", "message": decision})
        return state

    def trigger_go_live(self, state: dict[str, Any]) -> dict[str, Any]:
        state["status"] = "go_live"
        state["artifacts"] += ["go_live_checklist"]
        state["feedback_log"].append({"type": "go_live", "message": "Go-live checklist triggered"})
        return state
