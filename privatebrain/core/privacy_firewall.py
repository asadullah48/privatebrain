import re
from typing import Tuple
from privatebrain.core.models import PrivacyPolicy

class PrivacyFirewall:
    """
    PrivacyFirewall: Enforces air-gap outbound isolation and redacts PII
    (SSN, IBAN, Credit Card numbers) before context delivery.
    """
    # Regular expressions for PII
    SSN_PATTERN = re.compile(r'\b\d{3}-\d{2}-\d{4}\b')
    CC_PATTERN = re.compile(r'\b(?:4[0-9]{12}(?:[0-9]{3})?|5[1-5][0-9]{14}|3[47][0-9]{13})\b')
    IBAN_PATTERN = re.compile(r'\b[A-Z]{2}[0-9]{2}[A-Z0-9]{4}[0-9]{7}([A-Z0-9]?){0,16}\b')

    @classmethod
    def sanitize_text(cls, text: str, policy: PrivacyPolicy) -> Tuple[str, bool]:
        sanitized = text
        detected = False

        if policy.mask_ssn and cls.SSN_PATTERN.search(sanitized):
            sanitized = cls.SSN_PATTERN.sub('[REDACTED_SSN]', sanitized)
            detected = True

        if policy.mask_credit_card and cls.CC_PATTERN.search(sanitized):
            sanitized = cls.CC_PATTERN.sub('[REDACTED_CREDIT_CARD]', sanitized)
            detected = True

        if policy.mask_iban and cls.IBAN_PATTERN.search(sanitized):
            sanitized = cls.IBAN_PATTERN.sub('[REDACTED_IBAN]', sanitized)
            detected = True

        return sanitized, detected

    @classmethod
    def intercept_network_egress(cls, host: str, policy: PrivacyPolicy) -> bool:
        """
        Returns True if outbound connection is blocked (Air-Gap Enforced).
        """
        if policy.air_gap_enforced or policy.disallow_cloud_egress:
            # Block all non-loopback outbound requests
            if host not in ["127.0.0.1", "localhost", "0.0.0.0"]:
                return True
        return False
