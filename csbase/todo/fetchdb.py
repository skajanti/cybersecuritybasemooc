import sqlite3
import os

def fetchdb():
    if os.path.exists("todo.sqlite"):
        conn = sqlite3.connect("todo.sqlite")
        return conn
    else:
        conn = sqlite3.connect("todo.sqlite")
        conn.cursor().executescript("CREATE TABLE Tasks (user TEXT, task TEXT)")
        conn.commit()
        return conn