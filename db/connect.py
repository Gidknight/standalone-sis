import sqlite3
from datetime import datetime
def create_connection():
    conn = sqlite3.connect("./db/sis_py_standalone.sqlite")
    conn.row_factory = sqlite3.Row
    return conn

def get_now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")