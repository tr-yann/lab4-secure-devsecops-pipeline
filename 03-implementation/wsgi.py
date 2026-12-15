"""WSGI entry point for the secure companion container."""
from secure_app import create_app

app = create_app("/tmp/users.db")
