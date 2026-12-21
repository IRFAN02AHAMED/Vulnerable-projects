from app import create_app
from app.db import get_db, init_db
from app.utils.crypto import md5_hex

app = create_app()

with app.app_context():
    init_db()
    db = get_db()
    db.execute(
        "INSERT OR IGNORE INTO users (username, password, email, role) VALUES (?, ?, ?, 'admin')",
        ("admin", md5_hex("admin123"), "admin@example.com"),
    )
    db.commit()
