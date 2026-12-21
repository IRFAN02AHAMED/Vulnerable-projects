import os
import pickle
import time

from flask import current_app

from ..utils.crypto import decrypt, encrypt


def create_backup(payload):
    path = os.path.join(current_app.config["BACKUP_DIR"], f"backup-{int(time.time())}.bin")
    with open(path, "wb") as fh:
        fh.write(encrypt(pickle.dumps(payload)))
    return path


def restore_backup(blob):
    return pickle.loads(decrypt(blob))
