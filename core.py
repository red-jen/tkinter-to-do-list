from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Text, Boolean
from datetime import datetime

engine = create_engine('postgresql://postgres:Ren-ji24@localhost:5432/to_do_list')
meta = MetaData()
meta.reflect(bind=engine)

Todo = meta.tables['todos']
# Todo = Table(
#     "todos",
#     meta,
#     Column('id', Integer, primary_key=True),
#     Column('name', String(225)),
#     Column('description', Text),
#     Column('status', Boolean, default=False)  
# )


# with engine.begin() as conn:

#     meta.create_all(conn)  


def add_todo(name, description):
    with engine.begin() as conn:
        result = conn.execute(Todo.insert().values(name=name, description=description))
        return result.inserted_primary_key[0]

def get_all_todos():
    with engine.begin() as conn:
        result = conn.execute(Todo.select())
        return result.fetchall()

def update_todo_status(todo_id, status):
    with engine.begin() as conn:
        conn.execute(Todo.update().where(Todo.c.id == todo_id).values(status=status))

def delete_todo(todo_id):
    with engine.begin() as conn:
        conn.execute(Todo.delete().where(Todo.c.id == todo_id))





