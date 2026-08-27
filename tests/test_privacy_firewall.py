import pytest
from privatebrain.core.privacy_firewall import PrivacyFirewall
from privatebrain.core.models import PrivacyPolicy

def test_ssn_redaction():
    text = "Client SSN is 000-12-3456 on file."
    policy = PrivacyPolicy(mask_ssn=True)
    sanitized, detected = PrivacyFirewall.sanitize_text(text, policy)
    assert detected is True
    assert "000-12-3456" not in sanitized
    assert "[REDACTED_SSN]" in sanitized

def test_iban_redaction():
    text = "Wire to IBAN DE89370400440532013000 for settlement."
    policy = PrivacyPolicy(mask_iban=True)
    sanitized, detected = PrivacyFirewall.sanitize_text(text, policy)
    assert detected is True
    assert "DE89370400440532013000" not in sanitized
    assert "[REDACTED_IBAN]" in sanitized

def test_airgap_egress_interception():
    policy = PrivacyPolicy(air_gap_enforced=True)
    assert PrivacyFirewall.intercept_network_egress("api.openai.com", policy) is True
    assert PrivacyFirewall.intercept_network_egress("telemetry.cloud.com", policy) is True
    assert PrivacyFirewall.intercept_network_egress("127.0.0.1", policy) is False
