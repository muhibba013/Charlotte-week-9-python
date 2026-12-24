
"""Unit tests for the student telemetry parser."""

import unittest
import tempfile
import csv

from pathlib import Path

from student_telemetry_parser import parse_line, process_log


class TestParseLine(unittest.TestCase):

    def test_successful_psi_f_conversion(self):
        line = "WELL-01|2026-09-01T10:30:00|100|psi|68|F|ACTIVE"

        result = parse_line(line)

        self.assertEqual(result["well_id"], "WELL-01")
        self.assertEqual(result["pressure_kpa"], 689.48)
        self.assertEqual(result["temperature_c"], 20.0)
        self.assertEqual(result["status"], "ACTIVE")

    def test_successful_kpa_c_conversion(self):
        line = "WELL-02|2026-09-01T11:00:00|500|kPa|30|C|OFFLINE"

        result = parse_line(line)

        self.assertEqual(result["pressure_kpa"], 500.0)
        self.assertEqual(result["temperature_c"], 30.0)
        self.assertEqual(result["status"], "OFFLINE")

    def test_bad_numeric_value(self):
        line = "WELL-01|2026-09-01T10:30:00|abc|psi|68|F|ACTIVE"

        with self.assertRaises(ValueError):
            parse_line(line)

    def test_missing_field(self):
        line = "WELL-01|2026-09-01T10:30:00|100|psi|68|F"

        with self.assertRaises(ValueError):
            parse_line(line)

    def test_unsupported_pressure_unit(self):
        line = "WELL-01|2026-09-01T10:30:00|100|bar|68|F|ACTIVE"

        with self.assertRaises(ValueError):
            parse_line(line)

    def test_invalid_timestamp(self):
        line = "WELL-01|not-a-date|100|psi|68|F|ACTIVE"

        with self.assertRaises(ValueError):
            parse_line(line)

    def test_invalid_status(self):
        line = "WELL-01|2026-09-01T10:30:00|100|psi|68|F|UNKNOWN"

        with self.assertRaises(ValueError):
            parse_line(line)


class TestProcessLog(unittest.TestCase):

    def test_process_log_counts_and_line_numbers(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            source = Path(temp_dir) / "input.txt"
            output = Path(temp_dir) / "output" / "cleaned.csv"

            source.write_text(
                "# Telemetry records\n"
                "WELL-01|2026-09-01T10:30:00|100|psi|68|F|ACTIVE\n"
                "\n"
                "WELL-02|2026-09-01T11:00:00|abc|psi|68|F|ACTIVE\n"
                "WELL-03|2026-09-01T12:00:00|500|kPa|30|C|OFFLINE\n",
                encoding="utf-8"
            )

            valid_count, rejected_rows = process_log(source, output)

            self.assertEqual(valid_count, 2)
            self.assertEqual(len(rejected_rows), 1)
            self.assertEqual(rejected_rows[0][0], 4)

            with open(output, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

            self.assertEqual(len(rows), 2)
            self.assertEqual(
                reader.fieldnames,
                [
                    "well_id",
                    "timestamp",
                    "pressure_kpa",
                    "temperature_c",
                    "status"
                ]
            )


if __name__ == "__main__":
    unittest.main()
