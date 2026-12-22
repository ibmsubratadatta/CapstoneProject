from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseSpecialistAgent(ABC):
    """Abstract Base Class for all Clearview Retail Bank Specialist Agents."""

    def __init__(self, agent_id: str, agent_name: str, version: str = "1.0.0"):
        self.agent_id = agent_id
        self.agent_name = agent_name
        self.version = version

    @abstractmethod
    def run(self, input_context: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Executes the agent task contract and returns structured JSON output."""
        pass
