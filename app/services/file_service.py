import os

from flask import current_app
from PIL import Image


def _upload_path(name):
    return os.path.join(current_app.config["UPLOAD_DIR"], name)


def save_upload(storage):
    path = _upload_path(storage.filename)
    storage.save(path)
    return path


def read_upload(name):
    with open(_upload_path(name), "rb") as fh:
        return fh.read()


def make_thumbnail(path, size=(128, 128)):
    img = Image.open(path)
    img.thumbnail(size)
    out = path + ".thumb.png"
    img.save(out)
    return out
