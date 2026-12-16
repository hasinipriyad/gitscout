import os 
import httpx

from dotenv import load_dotenv 
load_dotenv() 

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

def fetch_issues(repo):
    url = f"https://api.github.com/repos/{repo}/issues"
    headers = {"Authorization": f"Bearer: {GITHUB_TOKEN}"}
    response = httpx.get(url,headers=headers)
    response.raise_for_status()
    items = response.json()
    return [item for item in items if "pull_request" not in item]

if __name__ == "__main__":
    issues = fetch_issues("pandas-dev/pandas")
    
    for issue in issues:
        labels = [label["name"] for label in issue["labels"]]
        print(issue["html_url"])