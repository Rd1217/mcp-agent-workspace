from fastapi.testclient import TestClient
from app import app
def test_tools():
    c=TestClient(app)
    assert c.post("/execute",json={"name":"add","arguments":{"a":2,"b":3}}).json()["result"]==5
    assert c.post("/execute",json={"name":"unknown","arguments":{}}).status_code==400
