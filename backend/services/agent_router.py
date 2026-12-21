from dataclasses import dataclass
import re

@dataclass
class AgentDecision:
    agent: str
    reason: str
    confidence: float

class CareerPilotRouter:
    """Deterministic manager for CareerPilot's specialist agents."""
    rules = [
        ("ResumeAgent", ("resume", "cv", "ats", "skill")),
        ("GitHubAgent", ("github", "repository", "repo", "code review")),
        ("InterviewAgent", ("interview", "question", "mock", "hr")),
        ("CodingAgent", ("code", "python", "fastapi", "react", "bug", "debug")),
    ]

    def route(self, message: str) -> AgentDecision:
        text = message.lower()
        for agent, keywords in self.rules:
            hits = sum(1 for word in keywords if re.search(r"\b" + re.escape(word) + r"\b", text))
            if hits:
                return AgentDecision(agent, f"Matched {hits} {agent.replace('Agent', '').lower()} signal(s)", min(.65 + hits * .1, .98))
        return AgentDecision("CareerCoachAgent", "General career request", .55)

router = CareerPilotRouter()
