import os
import sys
import tempfile


def before_all(context):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))


def before_scenario(context, scenario):
    from webapp import create_app
    context.tmpdir = tempfile.TemporaryDirectory()
    context.app = create_app({"DATABASE": os.path.join(context.tmpdir.name, "bdd.db"),
                              "TESTING": True})
    context.client = context.app.test_client()
    context.tickets = {}
    context.response = None


def after_scenario(context, scenario):
    context.tmpdir.cleanup()
