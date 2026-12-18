import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_goodbye_default():
    resp = client.get("/goodbye")
    assert resp.status_code == 200
    assert resp.json() == {"message": "Goodbye, World!"}


def test_goodbye_with_name():
    resp = client.get("/goodbye", params={"name": "Alice"})
    assert resp.status_code == 200
    assert resp.json() == {"message": "Goodbye, Alice!"}


def test_hello_default_regression():
    resp = client.get("/hello")
    assert resp.status_code == 200
    assert resp.json() == {"message": "Hello, World!"}


def test_hello_with_name_regression():
    resp = client.get("/hello", params={"name": "Alice"})
    assert resp.status_code == 200
    assert resp.json() == {"message": "Hello, Alice!"}


def test_unknown_route_returns_404():
    resp = client.get("/does-not-exist")
    assert resp.status_code == 404
