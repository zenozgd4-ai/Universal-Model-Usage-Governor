import sqlite3

def get_user(user_id):
    conn = sqlite3.connect('shop.db')
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return cur.fetchone()

def list_users():
    conn = sqlite3.connect('shop.db')
    cur = conn.cursor()
    cur.execute('SELECT * FROM users')
    return cur.fetchall()
