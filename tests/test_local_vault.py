import pytest
from privatebrain.core.local_vault import LocalVault
from privatebrain.core.models import PersonalArtifact, ArtifactType, VaultQuery, PrivacyPolicy

def test_local_vault_insert_and_search():
    vault = LocalVault()
    art = PersonalArtifact(
        artifact_id="NOTE-1",
        artifact_type=ArtifactType.WEALTH_NOTE,
        title="Venture Capital Allocation",
        raw_content="Allocated $100,000 into early-stage fintech seed fund."
    )
    vault.insert_artifact(art)
    assert vault.get_count() == 1
    
    query = VaultQuery(query_text="fintech seed fund", top_k=1)
    results = vault.search_memories(query, PrivacyPolicy())
    assert len(results) == 1
    assert results[0].artifact_id == "NOTE-1"
    assert results[0].relevance_score >= 0.5
