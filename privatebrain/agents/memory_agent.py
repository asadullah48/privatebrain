from typing import List
from privatebrain.core.models import VaultQuery, RetrievedMemory, PrivacyPolicy
from privatebrain.core.local_vault import LocalVault

class MemoryAgent:
    """
    MemoryAgent: Executes secure zero-knowledge semantic queries across encrypted partitions.
    """
    def __init__(self, vault: LocalVault):
        self.name = "MemoryAgent"
        self.version = "1.0.0"
        self.vault = vault

    def query_memories(self, query: VaultQuery, policy: PrivacyPolicy) -> List[RetrievedMemory]:
        return self.vault.search_memories(query, policy)
