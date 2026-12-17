from datetime import datetime

from sqlalchemy import ARRAY, BigInteger, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column 

from app.database import Base 

class Issue(Base):
    __tablename__ = "issues"

    id : Mapped[int] = mapped_column(primary_key=True)
    github_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    repo: Mapped[str]
    number: Mapped[int]
    title: Mapped[str]
    body: Mapped[str | None]
    url: Mapped[str]
    state: Mapped[str]
    labels: Mapped[list[str]] = mapped_column(ARRAY(String))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))