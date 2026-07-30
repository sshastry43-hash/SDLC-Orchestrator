from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class WorkflowStep:
    name: str
    status: str
    owner: str
    notes: List[str]


@dataclass
class ProjectSnapshot:
    idea: str
    current_status: str
    artifacts: List[str]
    approvals: Dict[str, bool]
    feedback: List[Dict[str, Any]]
