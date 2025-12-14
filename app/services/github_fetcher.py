import requests

def fetch_repo_data(repo_url: str):
    parts = repo_url.rstrip("/").split("/")
    owner, repo = parts[-2], parts[-1]

    base_url = f"https://api.github.com/repos/{owner}/{repo}"

    repo_info = requests.get(base_url).json()
    commits = requests.get(f"{base_url}/commits").json()
    languages = requests.get(f"{base_url}/languages").json()
    readme = requests.get(f"{base_url}/readme").status_code == 200

    return {
        "stars": repo_info.get("stargazers_count", 0),
        "commits": len(commits) if isinstance(commits, list) else 0,
        "languages": list(languages.keys()),
        "has_readme": readme
    }
