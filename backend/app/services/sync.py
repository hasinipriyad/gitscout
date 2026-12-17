from datetime import datetime, timezone

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert

from app.database import engine
from app.models.issue import Issue
from app.models.repo import Repo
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
        "state": issue["state"],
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
            "state": statement.excluded.state,
            "updated_at": statement.excluded.updated_at,
        },
    )

    with engine.begin() as connection:
        connection.execute(statement)

def get_last_synced(repo):
    with engine.connect() as connection:
        return connection.scalar(
            select(Repo.last_synced_at).where(Repo.name == repo)
        )


def save_last_synced(repo, synced_at):
    statement = insert(Repo).values(name=repo, last_synced_at=synced_at)

    statement = statement.on_conflict_do_update(
        index_elements=["name"],
        set_={"last_synced_at": statement.excluded.last_synced_at},
    )

    with engine.begin() as connection:
        connection.execute(statement)

def sync_repo(repo):
    started_at = datetime.now(timezone.utc)
    last_synced = get_last_synced(repo)

    issues = fetch_issues(repo, since=last_synced)
    rows = [to_row(repo, issue) for issue in issues]

    if rows:
        save_issues(rows)

    save_last_synced(repo, started_at)
    print(repo, "saved:", len(rows))


if __name__ == "__main__":
    for repo in REPOS:
        sync_repo(repo)
    
    with engine.connect() as connection:
        total = connection.scalar(select(func.count()).select_from(Issue))

    print("Total in database:", total)