from enum import Enum
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
import time

class ArtifactType(str, Enum):
    EMAIL = "EMAIL"
    WEALTH_NOTE = "WEALTH_NOTE"
    TAX_DOCUMENT = "TAX_DOCUMENT"
    BROWSING_HISTORY = "BROWSING_HISTORY"

class EncryptionStatus(str, Enum):
    PLAINTEXT_IN_FLIGHT = "PLAINTEXT_IN_FLIGHT"
    ENCRYPTED_AES256 = "ENCRYPTED_AES256"

class PersonalArtifact(BaseModel):
    artifact_id: str
    artifact_type: ArtifactType
    title: str
    raw_content: str
    tags: List[str] = Field(default_factory=list)
    timestamp: float = Field(default_factory=time.time)
    encryption_status: EncryptionStatus = EncryptionStatus.ENCRYPTED_AES256
    contains_pii: bool = False

class VaultQuery(BaseModel):
    query_id: str = "QRY-8812"
    query_text: str
    top_k: int = 3
    mask_pii: bool = True
    target_types: List[ArtifactType] = Field(default_factory=lambda: [
        ArtifactType.EMAIL, ArtifactType.WEALTH_NOTE, ArtifactType.TAX_DOCUMENT, ArtifactType.BROWSING_HISTORY
    ])

class RetrievedMemory(BaseModel):
    artifact_id: str
    artifact_type: ArtifactType
    title: str
    relevance_score: float # 0.0 to 1.0
    sanitized_content: str
    provenance_hash: str

class PrivacyPolicy(BaseModel):
    air_gap_enforced: bool = True
    disallow_cloud_egress: bool = True
    mask_ssn: bool = True
    mask_credit_card: bool = True
    mask_iban: bool = True
    auto_wipe_ephemeral_scratchpad: bool = True

class EgressAuditStatus(BaseModel):
    air_gap_active: bool = True
    total_outbound_blocked: int = 0
    zero_cloud_egress_verified: bool = True
    active_encrypted_records: int = 0
    audit_signature: str = "sha256_airgap_vault_valid"

class VaultQueryResult(BaseModel):
    query_id: str
    query_text: str
    retrieved_memories: List[RetrievedMemory]
    privacy_policy_applied: PrivacyPolicy
    egress_audit: EgressAuditStatus
    total_latency_ms: float
