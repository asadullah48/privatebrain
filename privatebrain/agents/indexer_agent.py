from typing import List
from privatebrain.core.models import PersonalArtifact, ArtifactType
from privatebrain.core.local_vault import LocalVault

class IndexerAgent:
    """
    IndexerAgent: Ingests personal financial documents, emails, wealth notes,
    and browser research into local encrypted partitions.
    """
    def __init__(self, vault: LocalVault):
        self.name = "IndexerAgent"
        self.version = "1.0.0"
        self.vault = vault

    def index_artifact(self, artifact: PersonalArtifact) -> str:
        self.vault.insert_artifact(artifact)
        return f"Artifact {artifact.artifact_id} encrypted & indexed in local vault."

    def seed_default_knowledge(self):
        sample_artifacts = [
            PersonalArtifact(
                artifact_id="DOC-TAX-2025",
                artifact_type=ArtifactType.TAX_DOCUMENT,
                title="2025 Schedule C & 1099-MISC Filing Summary",
                raw_content="Tax Year 2025 Schedule C gross business receipts: $340,000. Deductions: $42,500. SSN: 000-12-3456. Net taxable: $297,500.",
                tags=["tax", "schedule_c", "filing"]
            ),
            PersonalArtifact(
                artifact_id="NOTE-WEALTH-Q1",
                artifact_type=ArtifactType.WEALTH_NOTE,
                title="Q1 Private Equity Capital Call Allocation",
                raw_content="Committed $150,000 to Apex Growth Fund IV. Capital call wired via IBAN DE89370400440532013000 from Private Treasury Account.",
                tags=["wealth", "private_equity", "allocations"]
            ),
            PersonalArtifact(
                artifact_id="EMAIL-BROKER-01",
                artifact_type=ArtifactType.EMAIL,
                title="Interactive Brokers: Municipal Bond Portfolio Yield Confirmation",
                raw_content="Confirmed purchase of $50,000 Texas Municipal Revenue Bonds at 4.85% tax-exempt yield. Settled to account ending in 9981.",
                tags=["bonds", "yield", "fixed_income"]
            ),
            PersonalArtifact(
                artifact_id="BROWSE-HIST-01",
                artifact_type=ArtifactType.BROWSING_HISTORY,
                title="Research: Luxembourg SICAV-RAIF Private Asset Structuring",
                raw_content="Reviewed European RAIF asset protection regulations for family office cross-border holding trusts.",
                tags=["structuring", "sicav", "tax_planning"]
            )
        ]
        for art in sample_artifacts:
            self.vault.insert_artifact(art)
