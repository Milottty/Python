from typing import List, Optional
import sqlite3
from models import Item
from database import get_db_conn, init_db



def create_item(item:Item)->int:
    conn=get_db_conn()
    cursors=conn.cursor()
    cursors.execute(f"INSERT INTO items (name, description) VALUES (?,?)", (item.name, item.description,))
    conn.commit()
    conn.close()
    return cursors.lastrowid

def get_items()->List[Item]:
    conn = get_db_conn()
    items=conn.execute('Select * from items').fetchall()
    conn.close()
    return [Item(**dict(item)) for item in items]

def get_item(id:int)->Optional[Item]:
    conn=get_db_conn()
    item=conn.execute('Select * from items WHERE id=?', (id,)).fetchone()
    conn.close()
    if item is None:
        return None
    return item


def update_item(id:int,item:Item)->bool:
    conn = get_db_conn()
    cursor=conn.cursor()
    cursor.execute("""UPDATE items SET name=?, description=? WHERE id=?
    """,(item.name, item.description, id))
    conn.commit()


    return cursor.rowcount==1



def delete_item(id:int)->bool:
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute("""Delete from items  WHERE id=?
    """, (id,))
    conn.commit()
    deleted = cursor.rowcount
    return deleted ==1


if __name__=="__main__":
    print(get_items())
    print(delete_item(id=2))

