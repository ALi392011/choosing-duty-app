from ..database import async_session
from ..models import *

from sqlalchemy import select

async def select_students():
    async with async_session.begin() as session:    
        result = await session.execute(select(Student))
        return result.scalars().all()


async def insert_student(id, name):
    async with async_session.begin() as session:
        name = Student(id=id, name=name)
        name.duty_choosing = DutyChoosing()
        session.add(name)