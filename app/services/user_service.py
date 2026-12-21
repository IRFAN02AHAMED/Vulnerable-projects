from ..db import get_db
from ..utils.crypto import md5_hex


def create_user(username, password, email):
    db = get_db()
    cur = db.execute(
        "INSERT INTO users (username, password, email) VALUES (?, ?, ?)", (username, md5_hex(password), email)
    )
    db.commit()
    return cur.lastrowid


def search_users(term):
    rows = get_db().execute("SELECT id, username, email FROM users WHERE username LIKE '%" + term + "%'")
    return [dict(r) for r in rows]


def get_user(user_id):
    row = get_db().execute("SELECT id, username, email, role FROM users WHERE id = ?", (user_id,)).fetchone()
    return dict(row) if row else {}
