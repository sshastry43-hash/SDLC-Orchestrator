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
            "messages": [
                {"role": "assistant", "content": "I can help you design an SDLC workflow. Tell me the automation idea and I will guide you through discovery, approvals, testing, and go-live."},
            ],
            "approvals": {
                "business_context": False,
                "solution_design": False,
                "test_cases": False,
            },
        }
        return deepcopy(self.state)

    def confirm_business_context(self, state: dict[str, Any], feedback: str) -> dict[str, Any]:
        state.setdefault("messages", []).append({"role": "user", "content": feedback})

        if feedback.strip().lower() in {"confirmed", "approved", "yes"}:
            state["status"] = "requirements_ready"
            state["artifacts"] = ["BRD", "PRD", "PDD", "development_plan"]
            state["approvals"]["business_context"] = True
            state["feedback_log"].append({"type": "business_context", "message": "Business context confirmed"})
            state.setdefault("messages", []).append({"role": "assistant", "content": "Business context approved. I have prepared the BRD/PRD/PDD and the development plan for review."})
            return state

        state["status"] = "business_analysis"
        state["feedback_log"].append({"type": "business_context", "message": feedback})
        state.setdefault("messages", []).append({"role": "assistant", "content": "Thanks for the feedback. I will keep the discovery loop open until the business context is confirmed."})
        return state

    def approve_solution_design(self, state: dict[str, Any], decision: str) -> dict[str, Any]:
        state.setdefault("messages", []).append({"role": "user", "content": decision})

        if decision.strip().lower() in {"approved", "yes", "confirmed"}:
            state["status"] = "solution_design_confirmed"
            state["artifacts"] += ["SDD", "TRD"]
            state["approvals"]["solution_design"] = True
            state["feedback_log"].append({"type": "solution_design", "message": "Solution design approved"})
            state.setdefault("messages", []).append({"role": "assistant", "content": "Solution design approved. I am moving into test planning and UAT preparation."})
            return state

        state["status"] = "solution_design_review"
        state["feedback_log"].append({"type": "solution_design", "message": decision})
        state.setdefault("messages", []).append({"role": "assistant", "content": "The design needs another review. Please share the feedback or approval."})
        return state

    def confirm_test_cases(self, state: dict[str, Any], decision: str) -> dict[str, Any]:
        state.setdefault("messages", []).append({"role": "user", "content": decision})

        if decision.strip().lower() in {"approved", "yes", "confirmed"}:
            state["status"] = "test_cases_confirmed"
            state["artifacts"] += ["unit_test_cases", "uat_test_cases"]
            state["approvals"]["test_cases"] = True
            state["feedback_log"].append({"type": "testing", "message": "Test cases approved"})
            state.setdefault("messages", []).append({"role": "assistant", "content": "Test cases are approved. The go-live checklist can now be prepared."})
            return state

        state["status"] = "test_cases_review"
        state["feedback_log"].append({"type": "testing", "message": decision})
        state.setdefault("messages", []).append({"role": "assistant", "content": "The test cases need revision before go-live."})
        return state

    def trigger_go_live(self, state: dict[str, Any]) -> dict[str, Any]:
        state.setdefault("messages", []).append({"role": "assistant", "content": "Go-live checklist triggered. The deployment process is now ready for approval."})
        state["status"] = "go_live"
        state["artifacts"] += ["go_live_checklist"]
        state["feedback_log"].append({"type": "go_live", "message": "Go-live checklist triggered"})
        return state
