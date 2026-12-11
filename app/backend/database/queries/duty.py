from ..database import engine

from sqlalchemy import text

async def select_duty() -> dict:
    async with engine.begin() as conn:
        stmt_select_name = text("""
            select name from students 
            where id in 
            (select student_id from duty_choosing 
            order by duty_point_counter desc, student_id asc 
            limit 2)
        """)

        stmt_select_id = text("""
            select student_id from duty_choosing 
            order by duty_point_counter desc, student_id asc 
            limit 2
        """)

        result_names = await conn.execute(stmt_select_name)

        result_ids = await conn.execute(stmt_select_id)
        raw_values = result_ids.mappings().all()

        values = [row["student_id"] for row in raw_values]


        stmt_update_points = text("""
            update duty_choosing 
            set duty_point_counter = case
                when student_id = any(:ids) then 0
                else duty_point_counter + 1
            end
        """)

        await conn.execute(stmt_update_points, {"ids": values})


        return result_names.mappings().all()