from pydantic import BaseModel, ConfigDict
from app.models.task_status import TaskStatus

class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    status: TaskStatus

class TaskRead(BaseModel):
    id: int
    title: str
    status: TaskStatus

    model_config = ConfigDict(from_attributes=True)
