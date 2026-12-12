import sqlite3

def get_db_conn():
    conn=sqlite3.connect('database.db')
    conn.row_factory=sqlite3.Row
    return conn

def init_db():
    conn=get_db_conn()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS items(
        id integer primary key autoincrement,
        name varchar(100) not null,
        description TEXT
        )
        """)
        conn.commit()
    except DatabaseError as e:
        print(e)
    finally:
       conn.close
