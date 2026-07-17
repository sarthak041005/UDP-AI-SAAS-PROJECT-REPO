from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


# ==========================================
# Uploaded File Schemas
# ==========================================

class UploadedFileBase(BaseModel):
    filename: str
    file_type: str
    summary: Optional[str] = None
    category: Optional[str] = None
    priority: Optional[str] = None


class UploadedFileCreate(UploadedFileBase):
    pass


class UploadedFileResponse(UploadedFileBase):
    id: int
    upload_time: datetime

    class Config:
        from_attributes = True


# ==========================================
# Task Schemas
# ==========================================

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    priority: Optional[str] = None
    category: Optional[str] = None


class TaskCreate(TaskBase):
    uploaded_file_id: int


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    priority: Optional[str] = None
    category: Optional[str] = None
    status: Optional[str] = None
    completed: Optional[bool] = None


class TaskResponse(TaskBase):
    id: int
    status: str
    completed: bool
    created_at: datetime
    uploaded_file_id: int

    class Config:
        from_attributes = True


# ==========================================
# Reminder Schemas
# ==========================================

class ReminderBase(BaseModel):
    reminder_time: datetime


class ReminderCreate(ReminderBase):
    task_id: int


class ReminderResponse(ReminderBase):
    id: int
    sent: bool
    task_id: int

    class Config:
        from_attributes = True


# ==========================================
# AI Extraction Result Schema
# ==========================================

class AIExtractionResponse(BaseModel):
    title: str
    summary: str
    deadlines: List[str]
    action_items: List[str]
    priority: str
    category: str
    required_documents: List[str]