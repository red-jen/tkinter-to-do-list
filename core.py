from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Text, Boolean
from datetime import datetime

engine = create_engine('postgresql://postgres:Ren-ji24@localhost:5432/to_do_list')
meta = MetaData()
meta.reflect(bind=engine)

Todo = meta.tables['todos']
Todo = Table(
    "todos",
    meta,
    Column('id', Integer, primary_key=True),
    Column('name', String(225)),
    Column('description', Text),
    Column('status', Boolean, default=False)  
)


with engine.begin() as conn:

    meta.create_all(conn)  








