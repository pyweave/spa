from __future__ import annotations

from flask import Flask


def init_spa(app: Flask) -> Flask:
    """Mark an app as using PyWeave's server-rendered SPA navigation.

    The actual response behavior is provided by `pyweave.inertia.jinja`.
    This package exists so apps can depend on the SPA layer explicitly, the same
    way Laravel apps can install optional first-party packages.
    """
    app.config["PYWEAVE_SERVER_SPA"] = True
    return app
