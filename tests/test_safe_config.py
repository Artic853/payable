import unittest
from unittest.mock import patch
from payable.config import Settings


class SettingsTests(unittest.TestCase):
    def test_public_config_redacts_connections(self):
        cfg = Settings(redis_url="redis://demo:private@localhost/0",
                       razorpay_key_id="rzp_test_example", razorpay_key_secret="private")
        description = str(cfg.describe())
        for text in ["private", "localhost", "rzp_test", cfg.mandate_secret]:
            self.assertNotIn(text, description)

    @patch.dict("os.environ", {}, clear=True)
    def test_ephemeral_signing(self):
        self.assertNotEqual(Settings().mandate_secret, Settings().mandate_secret)

    def test_reject_invalid_settings(self):
        for value in (-1, 1.01, float("nan")):
            with self.assertRaises(ValueError):
                Settings(payment_failure_rate=value)
        with self.assertRaises(ValueError):
            Settings(razorpay_key_id="invalid", razorpay_key_secret="synthetic")
        with self.assertRaises(ValueError):
            Settings(razorpay_key_id="rzp_test_example", razorpay_key_secret="")
