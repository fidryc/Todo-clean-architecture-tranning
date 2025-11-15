import datetime
from sqlalchemy import CheckConstraint, ForeignKey, Index, String, Date, Enum, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from app.db.mixins.tag_mixin import TagMixin
from app.db.mixins.task_mixin import TaskMixin


class Base(DeclarativeBase):
    pass


class Tag(TagMixin, Base):
    __tablename__ = 'tags'
   
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    
    __table_args__ = (
        Index("idx_title", "title", postgresql_using="hash"),
    )


class Task(TaskMixin, Base):
    __tablename__ = "tasks"
     
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    description: Mapped[str] = mapped_column(String(1024), nullable=False)
    
    date_post: Mapped[datetime.date] = mapped_column(
        Date, nullable=False, default=datetime.date.today
    )
    date_update: Mapped[datetime.date] = mapped_column(
        Date, nullable=False, default=datetime.date.today, onupdate=datetime.date.today
    )

    status: Mapped[str] = mapped_column(
        Enum("process", "finished", "canceled", name="task_status_enum"), nullable=False
    )

    tag_id: Mapped[int] = mapped_column(
        ForeignKey("tags.id"), nullable=False, index=True, unique=False
    )

    __table_args__ = (
        Index("idx_status_hash", "status", postgresql_using="hash"),
        CheckConstraint("length(description) > 0", name="check_description_not_empty"),
    )