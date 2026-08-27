import pytest
from privatebrain.core.local_vault import LocalVault
from privatebrain.agents.indexer_agent import IndexerAgent
from privatebrain.agents.memory_agent import MemoryAgent
from privatebrain.core.models import VaultQuery, PrivacyPolicy

def test_memory_agent_query():
    vault = LocalVault()
    indexer = IndexerAgent(vault)
    indexer.seed_default_knowledge()
    
    memory_agent = MemoryAgent(vault)
    query = VaultQuery(query_text="Municipal Bond Yield", top_k=2)
    res = memory_agent.query_memories(query, PrivacyPolicy())
    assert len(res) >= 1
    assert any("Municipal" in m.title for m in res)
