from dataclasses import dataclass
from typing import List


@dataclass
class Agent:
    name: str
    role: str
    responsibilities: List[str]


class AgentRegistry:
    def __init__(self) -> None:
        self.agents = [
            Agent("Mother Agent", "orchestration", ["Coordinates all agents", "Manages feedback loops", "Oversees lifecycle progress"]),
            Agent("Business Analyst", "discovery", ["Gathers process and application context", "Asks clarifying questions", "Creates business understanding"]),
            Agent("Document Creator", "documentation", ["Creates BRD/PRD/PDD", "Creates SDD/TRD", "Maintains traceability"]),
            Agent("Developer Agent", "implementation", ["Develops the solution", "Coordinates environment access", "Produces solution design"]),
            Agent("Test Case Generator", "quality", ["Creates unit and UAT cases", "Captures success/failure scenarios"]),
            Agent("Project Manager", "delivery", ["Tracks milestones", "Builds dashboards", "Manages approvals and blockers"]),
        ]

    def list_agents(self) -> List[Agent]:
        return self.agents
