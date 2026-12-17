from datetime import datetime 

from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped, mapped_column 

from app.database import Base

class Repo(Base):
    __tablename__ = "repos"

    name : Mapped[str] = mapped_column(primary_key=True)
    last_synced_at : Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    state: Mapped[str]