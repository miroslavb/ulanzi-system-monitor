#!/usr/bin/env python3
import importlib.util
import pathlib
import unittest

AGENT = pathlib.Path(__file__).resolve().parents[1] / "agent" / "sysmon-agent.py"
spec = importlib.util.spec_from_file_location("sysmon_agent", AGENT)
assert spec is not None and spec.loader is not None
sysmon_agent = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sysmon_agent)


class TemperatureSelectionTests(unittest.TestCase):
    def test_k10temp_beats_generic_acpitz_zone(self):
        self.assertEqual(
            sysmon_agent._select_temp(
                {"acpitz": 22000},
                {"k10temp": 50125},
            ),
            50,
        )

    def test_priority_order_is_shared_across_zone_and_hwmon_sources(self):
        self.assertEqual(
            sysmon_agent._select_temp(
                {"cpu-thermal": 45000},
                {"k10temp": 50125},
            ),
            45,
        )

    def test_unknown_sensors_fall_back_to_hottest_valid_reading(self):
        self.assertEqual(
            sysmon_agent._select_temp(
                {"board": 33000},
                {"gpu": 47000},
            ),
            47,
        )


if __name__ == "__main__":
    unittest.main()
