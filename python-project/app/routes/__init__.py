from . import admin, auth, files, pages, proxy, users


def register_blueprints(app):
    for module in (admin, auth, files, pages, proxy, users):
        app.register_blueprint(module.bp)
