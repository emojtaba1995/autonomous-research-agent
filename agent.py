import os
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

class ResearchAgent:
    """A modular AI agent designed for structured topic investigation."""

    def __init__(self, role: str = "Senior Technical Researcher"):
        self.role = role
        self.memory: List[Dict[str, str]] = []

    def plan_steps(self, query: str) -> List[str]:
        """Decomposes a high-level goal into actionable sub-tasks."""
        return [
            f"1. Define core concepts and scope for: {query}",
            f"2. Gather key technical parameters and constraints",
            f"3. Synthesize findings into an executive summary"
        ]

    def run(self, topic: str) -> str:
        steps = self.plan_steps(topic)
        self.memory.append({"topic": topic, "plan": str(steps)})
        report = f"Agent Role: {self.role}\nTarget Topic: {topic}\n\nExecution Plan:\n"
        report += "\n".join(steps)
        return report

if __name__ == "__main__":
    agent = ResearchAgent()
    print(agent.run("Multi-Agent Cost Estimation Workflows"))
