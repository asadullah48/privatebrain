from fastapi.testclient import TestClient
from privatebrain.server import app

client = TestClient(app)

def test_server_dashboard_root():
    res = client.get("/")
    assert res.status_code == 200
    assert "PrivateBrain" in res.text

def test_server_healthz():
    res = client.get("/healthz")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"

def test_server_readyz():
    res = client.get("/readyz")
    assert res.status_code == 200
    assert res.json()["privacy_agents_active"] == 3

def test_server_firewall_status():
    res = client.get("/api/v1/privacy/firewall-status")
    assert res.status_code == 200
    assert res.json()["air_gap_active"] is True
    assert res.json()["zero_cloud_egress_verified"] is True

def test_server_query_api():
    payload = {
        "query_id": "QRY-TEST-01",
        "query_text": "Schedule C 1099 tax gross",
        "top_k": 2,
        "mask_pii": True,
        "target_types": ["TAX_DOCUMENT", "WEALTH_NOTE"]
    }
    res = client.post("/api/v1/vault/query", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert len(data["retrieved_memories"]) >= 1
    assert "[REDACTED_SSN]" in data["retrieved_memories"][0]["sanitized_content"]
