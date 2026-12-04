"""Unit tests for webhook payload signer."""

import unittest

from platform_ops.webhook_signer import sign_webhook_payload, verify_webhook_signature


class TestWebhookSigner(unittest.TestCase):
    def test_sign_and_verify(self) -> None:
        body = b'{"event":"alert"}'
        sig = sign_webhook_payload(body, "whsec_123")
        self.assertTrue(verify_webhook_signature(body, sig, "whsec_123"))
        self.assertFalse(verify_webhook_signature(body, sig, "wrong"))


if __name__ == "__main__":
    unittest.main()
