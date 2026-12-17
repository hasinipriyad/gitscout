import os 
import httpx

from datetime import timezone
from dotenv import load_dotenv 
load_dotenv() 

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

def fetch_issues(repo, since=None):
    url = f"https://api.github.com/repos/{repo}/issues"
    headers = {"Authorization": f"Bearer {GITHUB_TOKEN}"}
    params = {"per_page": 100, "sort": "created", "direction": "asc"}
    if since:
        params["since"] = since.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        params["state"] = "all"
    issues = []

    while url:
        response = httpx.get(url, headers=headers, params=params, timeout=30)
        response.raise_for_status()
        items = response.json()
        issues.extend(item for item in items if "pull_request" not in item)

        url = response.links.get("next", {}).get("url")
        params = None

    return issues