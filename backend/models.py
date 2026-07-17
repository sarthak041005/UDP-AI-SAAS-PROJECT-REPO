from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    Boolean,
    ForeignKey
)

from sqlalchemy.orm import relationship
from datetime import datetime

from database import Base


# ==========================================
# Uploaded Files Table
# ==========================================

class UploadedFile(Base):
    __tablename__ = "uploaded_files"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String(255), nullable=False)

    file_type = Column(String(50))

    upload_time = Column(DateTime, default=datetime.utcnow)

    summary = Column(Text)

    category = Column(String(100))

    priority = Column(String(50))

    # One uploaded file can generate many tasks
    tasks = relationship(
        "Task",
        back_populates="uploaded_file",
        cascade="all, delete"
    )


# ==========================================
# Task Table
# ==========================================

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(255), nullable=False)

    description = Column(Text)

    deadline = Column(DateTime)

    priority = Column(String(50))

    category = Column(String(100))

    status = Column(String(50), default="Pending")

    created_at = Column(DateTime, default=datetime.utcnow)

    completed = Column(Boolean, default=False)

    uploaded_file_id = Column(
        Integer,
        ForeignKey("uploaded_files.id")
    )

    uploaded_file = relationship(
        "UploadedFile",
        back_populates="tasks"
    )

    reminders = relationship(
        "Reminder",
        back_populates="task",
        cascade="all, delete"
    )


# ==========================================
# Reminder Table
# ==========================================

class Reminder(Base):
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)

    reminder_time = Column(DateTime)

    sent = Column(Boolean, default=False)

    task_id = Column(
        Integer,
        ForeignKey("tasks.id")
    )

    task = relationship(
        "Task",
        back_populates="reminders"
    )