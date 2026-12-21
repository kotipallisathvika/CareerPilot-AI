from pathlib import Path
import re
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from backend.services.agent_router import router
from backend.agents.registry import all_agents

BASE = Path(__file__).parent.parent
app = FastAPI(title="CareerPilot AI", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE / "frontend"), name="static")

SKILLS = {
    "python", "javascript", "typescript", "java", "react", "next.js", "node.js",
    "fastapi", "django", "sql", "postgresql", "sqlite", "mongodb", "docker",
    "aws", "git", "github", "rest api", "machine learning", "deep learning",
    "llm", "rag", "langchain", "prompt engineering", "nlp", "pandas", "numpy",
    "scikit-learn", "tensorflow", "pytorch", "html", "css", "tailwind", "redis"
}

class AnalyzeRequest(BaseModel):
    resume: str
    job_description: str

class GithubRequest(BaseModel):
    url: str

class InterviewRequest(BaseModel):
    role: str
    skills: str = ""

class RouteRequest(BaseModel):
    message: str

def extract_skills(text: str):
    lower = text.lower()
    return sorted(skill for skill in SKILLS if re.search(r"(?<![a-z])" + re.escape(skill) + r"(?![a-z])", lower))

@app.get("/")
def home():
    return FileResponse(BASE / "frontend" / "index.html")

@app.get("/api/agents")
def list_agents():
    return {"agents": all_agents(), "architecture": "manager-router with specialist agents"}

@app.post("/api/route")
def route_request(payload: RouteRequest):
    decision = router.route(payload.message)
    return {"agent": decision.agent, "reason": decision.reason, "confidence": decision.confidence}

@app.post("/api/analyze")
def analyze(payload: AnalyzeRequest):
    if not payload.resume.strip() or not payload.job_description.strip():
        raise HTTPException(400, "Both resume and job description are required")
    resume_skills = set(extract_skills(payload.resume))
    job_skills = set(extract_skills(payload.job_description))
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    score = round((len(matched) / len(job_skills)) * 100) if job_skills else 0
    suggestions = []
    if missing:
        suggestions.append(f"Add evidence for: {', '.join(missing[:5])}.")
    if not re.search(r"\d+%|\d+\s*(users|projects|ms|seconds|years|x)", payload.resume.lower()):
        suggestions.append("Add measurable impact such as performance, users, accuracy, or time saved.")
    if not re.search(r"(built|developed|implemented|designed|created)", payload.resume.lower()):
        suggestions.append("Start project bullets with strong action verbs like Built, Implemented, or Designed.")
    return {"score": score, "resume_skills": sorted(resume_skills), "job_skills": sorted(job_skills), "matched": matched, "missing": missing, "suggestions": suggestions}

@app.post("/api/github-review")
async def github_review(payload: GithubRequest):
    match = re.search(r"github\.com/([^/]+)/([^/#]+)", payload.url.strip())
    if not match:
        raise HTTPException(400, "Enter a valid GitHub repository URL")
    owner, repo = match.group(1), match.group(2).removesuffix(".git")
    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(f"https://api.github.com/repos/{owner}/{repo}")
    if response.status_code != 200:
        raise HTTPException(response.status_code, "Repository could not be found")
    data = response.json()
    topics = data.get("topics", [])
    return {"name": data["full_name"], "description": data.get("description"), "stars": data.get("stargazers_count", 0), "language": data.get("language"), "topics": topics, "url": data["html_url"], "resume_tip": "Mention the problem solved, your technical contribution, and one measurable outcome."}

@app.post("/api/interview")
def interview_questions(payload: InterviewRequest):
    role = payload.role.strip() or "Software Engineer"
    skills = extract_skills(payload.skills)
    questions = [f"Explain one project that best demonstrates your fit for a {role} position.", "Describe a difficult technical bug you solved and how you validated the fix.", "How do you design code that is maintainable and easy to test?"]
    if any(s in skills for s in {"llm", "rag", "langchain", "machine learning"}):
        questions += ["How would you evaluate the quality of an LLM or RAG application?", "What are common failure modes in an AI workflow and how would you reduce them?"]
    return {"role": role, "questions": questions[:6], "detected_skills": skills}

