from fastapi.testclient import TestClient
from app.main import app
from app.services.llm import get_llm_service

class TestLLMService:
    def chat(self, messages):
        return "Test response"
    
app.dependency_overrides[get_llm_service] = lambda: TestLLMService()
client = TestClient(app)

def test_chat_ok():
    r = client.post("/api/chat", json={
        "messages": [
            {"role": "user", "content": "Привет, как дела?"}
        ]
    })
    assert r.status_code == 200
    assert r.json() == {"answer": "Test response"}
    
# def test_chat_rejects_system_role():
#     r = client.post("/api/chat", json={"messages": [{"role": "system", "content": "x"}]})
#     assert r.status_code == 422
    
def test_chat_file_ok():
    r = client.post(
        '/api/chat/file',
        data={"question": "Что в файле?"},
        files={"file": ("test.txt", b"Hello world!")}
    )
    assert r.status_code == 200
    assert r.json() == {"answer": "Test response"}
    