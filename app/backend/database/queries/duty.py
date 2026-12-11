from ..database import engine
from ..models import Student, DutyChoosing, State

from sqlalchemy import select, desc, asc, bindparam, update

students = Student.__table__
duty_choosing = DutyChoosing.__table__
states = State.__table__


async def select_duty():
    async with engine.begin() as conn:
        stmt_select_id = (
            select(duty_choosing)
            .order_by(
                desc(duty_choosing.c.duty_points),
                asc(duty_choosing.c.student_id),
            )
            .limit(1)
        )

        stmt_select_name = (
            select(students.c.name)
            .where(students.c.id == bindparam("id"))
        )

        selected_id = await conn.execute(stmt_select_id)
        selected_name = await conn.execute(stmt_select_name, {"id": selected_id.scalar()})

        return selected_name.scalar()


# async def update_duty_points(id):
#     async with engine.begin() as conn:
#         stmt_update_points = text("""
#             update duty_choosing 
#             set duty_point_counter = case
#                 when student_id = :id then 0
#                 else duty_point_counter + 1
#             end
#         """)

#         await conn.execute(stmt_update_points, {"id": id})
