from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.post("/review-github")
async def review_github(data: dict):
    username = data.get("username", "unknown")
    # ponytail: mock data, swap for PyGithub when real
    return {
        "username": username,
        "repos": 12,
        "languages": {"Python": 5, "JavaScript": 4, "TypeScript": 3},
        "stars": 45,
        "contributions_2026": 87,
        "score": 72,
    }

@app.post("/review-resume")
async def review_resume(data: dict):
    text = data.get("text", "")
    # ponytail: basic keyword match, swap for spaCy NER when needed
    skills = [w for w in ["Python", "React", "Docker", "SQL", "AWS", "Java", "TypeScript", "C++", "Go", "GraphQL"] if w.lower() in text.lower()]
    return {
        "skills_detected": skills,
        "education": ["Extracted from text"],
        "score": min(100, len(skills) * 15),
        "missing_keywords": [s for s in ["Docker", "GraphQL", "AWS"] if s not in skills],
    }

@app.post("/review-linkedin")
async def review_linkedin(data: dict):
    url = data.get("url", "")
    # ponytail: LinkedIn blocks scrapers, mock always falls back
    return {
        "profile_url": url,
        "current_role": "Software Engineer (mock)",
        "experience_years": 3,
        "skills": ["Python", "React", "Communication"],
        "score": 68,
        "note": "LinkedIn scraping is unreliable. Paste profile text for accurate analysis.",
    }

@app.post("/full-review")
async def full_review(data: dict):
    github = await review_github({"username": data.get("username", "")})
    resume = await review_resume({"text": data.get("resume_text", "")})
    linkedin = await review_linkedin({"url": data.get("linkedin_url", "")})
    scores = [github["score"], resume["score"], linkedin["score"]]
    overall = sum(scores) // len(scores)
    return {
        "overall_score": overall,
        "missing_projects": ["Open source contribution", "AI/ML project"],
        "weak_skills": ["Docker", "GraphQL"],
        "resume_score": resume["score"],
        "suggestions": [
            "Add more quantifiable metrics",
            "Include a portfolio link",
            "Contribute to open source",
        ],
        "hiring_readiness": "Medium" if overall < 80 else "High",
        "detailed_feedback": f"Candidate scores {overall}/100. Strengths in {', '.join(resume.get('skills_detected', [])[:3] or ['programming'])}. Consider building public projects to showcase skills.",
        "sources": {"github": github, "resume": resume, "linkedin": linkedin},
    }
