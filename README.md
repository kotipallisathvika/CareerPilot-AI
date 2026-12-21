# CareerPilot AI

CareerPilot AI is an original resume, job-matching, GitHub-review, and interview-preparation assistant. It extracts technical skills from a resume and job description, calculates a transparent match score, identifies missing skills, and helps candidates prepare for interviews.

## Multi-agent architecture

CareerPilot uses a deterministic manager router that dispatches requests to specialist agents: ResumeAgent, GitHubAgent, InterviewAgent, CodingAgent, and CareerCoachAgent. The routing layer is intentionally transparent and testable, so each agent can be expanded independently.

The current registry contains eight agents: Chat, System, Browser, GitHub, Coding, Debug, Resume, and Interview. Each agent has a clear purpose and trigger vocabulary, making the system easy to extend with voice, local LLM, memory, and browser tools.

## Features

- Resume-to-job skill overlap scoring
- Missing skill detection and actionable suggestions
- GitHub repository metadata review through the GitHub API
- Responsive browser dashboard
- Local-first heuristic analysis with no API key required

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000.

## Resume description

**ResumeFlow AI — AI Resume & Job Matching Platform** | Python, FastAPI, JavaScript, REST API

- Built a resume analysis platform that extracts technical skills, calculates job-description match scores, and identifies missing qualifications.
- Developed a responsive dashboard with FastAPI APIs for skill analysis, actionable resume suggestions, and GitHub repository review.
- Integrated GitHub REST API metadata to help users convert software projects into evidence-based resume achievements.

