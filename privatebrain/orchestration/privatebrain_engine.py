import time
from typing import List, Dict, Any, Optional
from privatebrain.core.models import (
    PersonalArtifact, VaultQuery, RetrievedMemory, PrivacyPolicy,
    EgressAuditStatus, VaultQueryResult
)
from privatebrain.core.local_vault import LocalVault
from privatebrain.agents.indexer_agent import IndexerAgent
from privatebrain.agents.memory_agent import MemoryAgent
from privatebrain.agents.privacy_agent import PrivacyAgent

class PrivateBrainEngine:
    """
    PrivateBrainEngine: Unified on-device privacy coordinator linking encrypted indexing,
    air-gap egress validation, and secure memory retrieval.
    """
    def __init__(self, policy: Optional[PrivacyPolicy] = None):
        self.policy = policy or PrivacyPolicy()
        self.vault = LocalVault()
        self.indexer_agent = IndexerAgent(self.vault)
        self.memory_agent = MemoryAgent(self.vault)
        self.privacy_agent = PrivacyAgent()

        # Seed initial knowledge
        self.indexer_agent.seed_default_knowledge()

    def query_vault(self, query: VaultQuery) -> VaultQueryResult:
        t0 = time.time()

        # Step 1: Secure Retrieval
        memories = self.memory_agent.query_memories(query, self.policy)

        # Step 2: Privacy & Air-Gap Audit
        audit = self.privacy_agent.enforce_privacy(self.policy, self.vault.get_count())

        duration = round((time.time() - t0) * 1000.0, 2)

        return VaultQueryResult(
            query_id=query.query_id,
            query_text=query.query_text,
            retrieved_memories=memories,
            privacy_policy_applied=self.policy,
            egress_audit=audit,
            total_latency_ms=duration
        )

    def ingest_document(self, artifact: PersonalArtifact) -> str:
        return self.indexer_agent.index_artifact(artifact)
