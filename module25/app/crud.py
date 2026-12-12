from typing import List, Optional
import sqlite3
from app.models import Item
from app.database import get_db_conn, init



def create_item(item:Item)-int:
    conn=get_db_conn()
    cursors=conn.cursor()
    cursors.execute(f"INSERT INTO items (name, description) VALUES (?,?)", (item.name, item.description
                                                                            if))
    conn.commit()
    conn.close()
    return cursors.lastrowid

if __name__="__main__":
    if
