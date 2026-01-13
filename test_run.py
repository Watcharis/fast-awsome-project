"""Quick local verification using TestClient"""
from fastapi.testclient import TestClient
from main import app


def run_checks():
    client = TestClient(app)
    print("GET / ->", client.get("/").json())
    print("GET /api/v1 ->", client.get("/api/v1").json())
    print("GET /api/v1/users ->", client.get("/api/v1/users").json())
    print("GET /api/v1/items ->", client.get("/api/v1/items").json())


if __name__ == "__main__":
    run_checks()
