from sqlalchemy import Column, Integer, String
from app.db.database import Base
from app.models.task_status import TaskStatus

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    status = Column(String, default=TaskStatus.open.value)
