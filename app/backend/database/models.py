from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import JSONB

from .database import Base


class Student(Base):
    __tablename__ = "students"

    id = mapped_column(String, primary_key=True)
    name = mapped_column(String)

    duty_choosing = relationship("DutyChoosing", back_populates="student", uselist=False)


class DutyChoosing(Base):
    __tablename__ = "duty_choosing"

    student_id = mapped_column(String, ForeignKey("students.id"), primary_key=True)
    duty_points = mapped_column(Integer, index=True, default=0)

    student = relationship("Student", back_populates="duty_choosing")


class State(Base):
    __tablename__ = "states"

    key = mapped_column(String, primary_key=True)
    value = mapped_column(JSONB, nullable=True)
