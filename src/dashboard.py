from __future__ import annotations

from typing import Any


class DashboardService:
    def build_dashboard(self, state: dict[str, Any]) -> dict[str, Any]:
        return {
            "idea": state.get("idea", ""),
            "status": state.get("status", "unknown"),
            "artifacts": state.get("artifacts", []),
            "feedback_count": len(state.get("feedback_log", [])),
            "summary": "Lifecycle is moving through human approvals and feedback checkpoints.",
        }
