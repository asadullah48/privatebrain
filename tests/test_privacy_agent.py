import pytest
from privatebrain.agents.privacy_agent import PrivacyAgent
from privatebrain.core.models import PrivacyPolicy

def test_privacy_agent_enforce():
    agent = PrivacyAgent()
    policy = PrivacyPolicy(air_gap_enforced=True, disallow_cloud_egress=True)
    status = agent.enforce_privacy(policy, total_records=10)
    assert status.air_gap_active is True
    assert status.zero_cloud_egress_verified is True
    assert status.active_encrypted_records == 10

def test_privacy_agent_block_outbound():
    agent = PrivacyAgent()
    policy = PrivacyPolicy(air_gap_enforced=True)
    blocked = agent.verify_outbound_attempt("cloud.external-ai.com", policy)
    assert blocked is True
    assert agent.blocked_egress_count == 1
