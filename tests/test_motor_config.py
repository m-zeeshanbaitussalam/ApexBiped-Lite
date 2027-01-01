"""Tests for ApexBiped-Lite motor configuration auditor."""

import unittest
from pathlib import Path

from tools.validate_motor_config import audit_motor_config


class TestMotorConfigAudit(unittest.TestCase):
    def test_flags_upstream_infinity_and_voltage_thresholds(self):
        cfg_path = Path(__file__).resolve().parent.parent / "motor_configuration.json"
        report = audit_motor_config(cfg_path)
        self.assertFalse(report["strict_rfc8259_json"])
        joined = " ".join(report["warnings"])
        self.assertIn("position_limit_upper", joined)
        self.assertIn("undervoltage_threshold", joined)


if __name__ == "__main__":
    unittest.main()
