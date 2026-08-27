import pytest
from privatebrain.core.local_vault import LocalVault
from privatebrain.agents.indexer_agent import IndexerAgent
from privatebrain.core.models import PersonalArtifact, ArtifactType

def test_indexer_seed_knowledge():
    vault = LocalVault()
    indexer = IndexerAgent(vault)
    indexer.seed_default_knowledge()
    assert vault.get_count() >= 4
