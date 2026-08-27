import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any

from privatebrain.core.models import (
    VaultQuery, VaultQueryResult, PersonalArtifact, EgressAuditStatus
)
from privatebrain.orchestration.privatebrain_engine import PrivateBrainEngine

app = FastAPI(
    title="PrivateBrain Local Finance Memory Gateway",
    version="1.0.0",
    description="Air-Gapped On-Device Personal Finance Memory Agent with Zero Cloud Egress"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = PrivateBrainEngine()

# Mount Static UI Files
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/")
def serve_dashboard():
    index_file = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return {"service": "PrivateBrain", "status": "active", "docs": "/docs"}

@app.get("/healthz")
def healthz():
    return {"status": "healthy", "service": "PrivateBrain", "version": "1.0.0"}

@app.get("/readyz")
def readyz():
    return {"status": "ready", "privacy_agents_active": 3}

@app.post("/api/v1/vault/query", response_model=VaultQueryResult)
def query_vault(query: VaultQuery):
    return engine.query_vault(query)

@app.post("/api/v1/vault/ingest")
def ingest_artifact(artifact: PersonalArtifact):
    msg = engine.ingest_document(artifact)
    return {"status": "success", "message": msg}

@app.get("/api/v1/privacy/firewall-status", response_model=EgressAuditStatus)
def firewall_status():
    return engine.privacy_agent.enforce_privacy(engine.policy, engine.vault.get_count())
