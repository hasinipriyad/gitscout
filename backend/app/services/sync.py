from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert

from app.database import engine
from app.models.issue import Issue
from app.services.github import fetch_issues

REPOS = [
    "pandas-dev/pandas",
    "scikit-learn/scikit-learn",
    "streamlit/streamlit",
    "mui/material-ui",
    "excalidraw/excalidraw",
]


def to_row(repo, issue):
    return {
        "github_id": issue["id"],
        "repo": repo,
        "number": issue["number"],
        "title": issue["title"],
        "body": issue["body"],
        "url": issue["html_url"],
        "labels": [label["name"] for label in issue["labels"]],
        "updated_at": datetime.fromisoformat(issue["updated_at"]),
    }

def save_issues(rows):
    statement = insert(Issue).values(rows)

    statement = statement.on_conflict_do_update(
        index_elements=["github_id"],
        set_={
            "title": statement.excluded.title,
            "body": statement.excluded.body,
            "labels": statement.excluded.labels,
            "updated_at": statement.excluded.updated_at,
        },
    )

    with engine.begin() as connection:
        connection.execute(statement)

def sync_repo(repo):
    issues = fetch_issues(repo)
    rows = [to_row(repo, issue) for issue in issues]

    if rows:
        save_issues(rows)

    print(repo, "saved:", len(rows))


if __name__ == "__main__":
    for repo in REPOS:
        sync_repo(repo)
    
    with engine.connect() as connection:
        total = connection.scalar(select(func.count()).select_from(Issue))

    print("Total in database:", total)