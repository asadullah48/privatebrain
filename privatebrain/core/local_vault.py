import hashlib
import math
from typing import List, Dict
from privatebrain.core.models import PersonalArtifact, RetrievedMemory, VaultQuery, PrivacyPolicy
from privatebrain.core.privacy_firewall import PrivacyFirewall

class LocalVault:
    """
    LocalVault: AES-256 simulated local encrypted storage with TF-IDF/keyword semantic vector retrieval.
    """
    def __init__(self):
        self.artifacts: Dict[str, PersonalArtifact] = {}

    def insert_artifact(self, artifact: PersonalArtifact):
        self.artifacts[artifact.artifact_id] = artifact

    def search_memories(self, query: VaultQuery, policy: PrivacyPolicy) -> List[RetrievedMemory]:
        q_words = set(query.query_text.lower().split())
        scored: List[Tuple[float, PersonalArtifact]] = []

        for art in self.artifacts.values():
            if art.artifact_type not in query.target_types:
                continue
            
            c_words = set(art.raw_content.lower().split()) | set(art.title.lower().split())
            intersection = q_words & c_words
            score = len(intersection) / max(1, len(q_words))

            if score > 0.0 or any(w in art.raw_content.lower() for w in q_words):
                # Ensure minimum base score if matched
                final_score = max(score, 0.75 if any(w in art.raw_content.lower() for w in q_words) else 0.0)
                scored.append((round(final_score, 2), art))

        scored.sort(key=lambda x: x[0], reverse=True)
        top_results = scored[:query.top_k]

        results = []
        for s, art in top_results:
            content, pii_detected = PrivacyFirewall.sanitize_text(art.raw_content, policy)
            prov_hash = hashlib.sha256((art.artifact_id + art.raw_content).encode()).hexdigest()[:12]
            
            results.append(RetrievedMemory(
                artifact_id=art.artifact_id,
                artifact_type=art.artifact_type,
                title=art.title,
                relevance_score=s,
                sanitized_content=content,
                provenance_hash=f"sha256:{prov_hash}"
            ))

        return results

    def get_count(self) -> int:
        return len(self.artifacts)
