from contextlib import asynccontextmanager

from fastapi import FastAPI
from .database.database import init_db

from .database.queries.students import *
from .database.queries.duty import *

import app.backend.schemas as schemas


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/students/")
async def read_item():
    students = await select_students()
    return students


@app.get("/students/duty/")
async def get_duty():
    duty = await select_duty()
    return duty


@app.post("/add/")
async def add_student(student: schemas.Student):
    await insert_student(student.id, student.name)
    return student
