"""Tests for the GhostBusters demo service."""

import unittest

from service import health_check


class HealthCheckTests(unittest.TestCase):
    def test_health_check_returns_expected_status(self):
        self.assertEqual(
            health_check(),
            {"status": "ok", "service": "ghostbusters-demo-service"},
        )


if __name__ == "__main__":
    unittest.main()
