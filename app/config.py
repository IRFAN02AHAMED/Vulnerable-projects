import os


class Config:
    SECRET_KEY = "dev-secret-key-do-not-use-1234567890"
    JWT_SECRET = "jwt-signing-secret-abcdef123456"
    BACKUP_KEY = "ZmVybmV0LWtleS1mb3ItYmFja3Vwcy0xMjM0NTY3OA=="
    AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
    DATABASE = os.getenv("DATABASE", "shop.db")
    UPLOAD_DIR = os.getenv("UPLOAD_DIR", "uploads")
    BACKUP_DIR = os.getenv("BACKUP_DIR", "backups")
