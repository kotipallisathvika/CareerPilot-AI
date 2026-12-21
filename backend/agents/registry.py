from dataclasses import dataclass

@dataclass(frozen=True)
class Agent:
    name: str
    icon: str
    description: str
    triggers: tuple[str, ...]

AGENTS = (
    Agent("ChatAgent", "💬", "General career questions", ("hello", "explain", "what is")),
    Agent("SystemAgent", "🖥️", "Local productivity actions", ("open", "launch", "system")),
    Agent("BrowserAgent", "🌐", "Web and internship research", ("search", "internship", "website")),
    Agent("GitHubAgent", "🐙", "Repository analysis", ("github", "repository", "repo")),
    Agent("CodingAgent", "💻", "Code generation and design", ("code", "api", "python", "react")),
    Agent("DebugAgent", "🐛", "Error diagnosis", ("error", "bug", "debug", "traceback")),
    Agent("ResumeAgent", "📄", "Resume and ATS analysis", ("resume", "cv", "ats", "skills")),
    Agent("InterviewAgent", "🎤", "Interview practice", ("interview", "mock", "question")),
)

def all_agents():
    return [{"name": a.name, "icon": a.icon, "description": a.description, "triggers": list(a.triggers)} for a in AGENTS]
