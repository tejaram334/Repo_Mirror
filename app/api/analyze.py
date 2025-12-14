from fastapi import APIRouter
from app.services.github_fetcher import fetch_repo_data
from app.services.scoring import calculate_score
from app.services.summary_ai import generate_summary
from app.services.roadmap import generate_roadmap

router = APIRouter()

@router.post("/")
def analyze_repo(repo_url: str):
    data = fetch_repo_data(repo_url)

    score = calculate_score(data)
    summary = generate_summary(data, score)
    roadmap = generate_roadmap(data, score)

    return {
        "score": score,
        "summary": summary,
        "roadmap": roadmap
    }
