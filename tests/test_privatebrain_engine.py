import pytest
from privatebrain.orchestration.privatebrain_engine import PrivateBrainEngine
from privatebrain.core.models import VaultQuery

def test_privatebrain_engine_end_to_end():
    engine = PrivateBrainEngine()
    query = VaultQuery(query_text="Schedule C Gross business receipts tax", top_k=2)
    result = engine.query_vault(query)
    
    assert len(result.retrieved_memories) >= 1
    assert result.egress_audit.zero_cloud_egress_verified is True
    # Verify SSN redacted
    top_mem = result.retrieved_memories[0]
    assert "[REDACTED_SSN]" in top_mem.sanitized_content
    assert "000-12-3456" not in top_mem.sanitized_content
