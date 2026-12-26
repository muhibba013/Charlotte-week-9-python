
"""Week 9 Class 4 STUDENT LAB — completed TODO sections.
Input is synthetic training data; do not change supplied source log.
"""

from pathlib import Path
import csv
import math
from datetime import datetime

PSI_TO_KPA = 6.8947572932


def parse_line(line: str) -> dict:
    """Return normalized record with well_id, timestamp, pressure_kpa,
    temperature_c and status. Raise ValueError on invalid rows.
    """

    # TODO 1: Split on | and check exactly seven fields.
    fields = [field.strip() for field in line.strip().split("|")]

    if len(fields) != 7:
        raise ValueError("Invalid row: expected exactly seven fields.")

    well_id, timestamp, pressure, pressure_unit, temperature, temperature_unit, status = fields

    # TODO 2: Convert numeric strings and validate missing/negative readings.
    if not well_id:
        raise ValueError("Invalid row: well ID cannot be blank.")

    if not all([timestamp, pressure, pressure_unit,
                temperature, temperature_unit, status]):
        raise ValueError("Invalid row: missing required field.")

    try:
        pressure = float(pressure)
        temperature = float(temperature)
    except ValueError:
        raise ValueError(
            "Invalid row: pressure and temperature must be numeric."
        )

    if not math.isfinite(pressure) or not math.isfinite(temperature):
        raise ValueError("Invalid row: readings must be finite numbers.")

    if pressure < 0:
        raise ValueError("Invalid row: pressure cannot be negative.")

    # Validate ISO timestamp.
    try:
        datetime.fromisoformat(timestamp)
    except ValueError:
        raise ValueError("Invalid row: timestamp must be ISO format.")

    # Validate status.
    status = status.upper()

    if status not in ("ACTIVE", "OFFLINE"):
        raise ValueError("Invalid row: status must be ACTIVE or OFFLINE.")

    # TODO 3: Convert PSI/kPa and F/C; reject unsupported units.
    pressure_unit = pressure_unit.upper()
    temperature_unit = temperature_unit.upper()

    if pressure_unit == "PSI":
        pressure_kpa = pressure * PSI_TO_KPA
    elif pressure_unit == "KPA":
        pressure_kpa = pressure
    else:
        raise ValueError("Unsupported pressure unit.")

    if temperature_unit == "F":
        temperature_c = (temperature - 32) * 5 / 9
    elif temperature_unit == "C":
        temperature_c = temperature
    else:
        raise ValueError("Unsupported temperature unit.")

    # TODO 4: Return a dictionary using standardized output keys.
    return {
        "well_id": well_id,
        "timestamp": timestamp,
        "pressure_kpa": round(pressure_kpa, 2),
        "temperature_c": round(temperature_c, 2),
        "status": status
    }


def process_log(source: Path, output: Path) -> tuple[int, list[tuple[int, str]]]:
    """Read source text, skip comments, save valid rows as CSV,
    and report rejected rows with their original line numbers.
    """

    valid_count = 0
    rejected_rows = []

    # TODO 5: Use 'with open' and enumerate(..., start=1).
    output.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "well_id",
        "timestamp",
        "pressure_kpa",
        "temperature_c",
        "status"
    ]

    with open(source, "r", encoding="utf-8") as infile:

        with open(output, "w", newline="", encoding="utf-8") as outfile:

            writer = csv.DictWriter(outfile, fieldnames=fieldnames)
            writer.writeheader()

            for line_number, line in enumerate(infile, start=1):

                line = line.strip()

                # Skip empty lines and comments.
                if not line or line.startswith("#"):
                    continue

                # TODO 6: Use try/except ValueError around parse_line.
                try:
                    record = parse_line(line)

                    # TODO 7: Write normalized records with csv.DictWriter.
                    writer.writerow(record)

                    valid_count += 1

                except ValueError as error:
                    rejected_rows.append((line_number, str(error)))

    return valid_count, rejected_rows


if __name__ == "__main__":

    root = Path(__file__).resolve().parent

    source = root / "drilling_telemetry_raw.txt"
    output = root / "outputs" / "normalized_telemetry.csv"

    if not source.exists():
        print(f"Source file not found: {source}")
    else:
        valid_count, rejected_rows = process_log(source, output)

        print(f"Valid records processed: {valid_count}")
        print(f"Rejected records: {len(rejected_rows)}")

        for line_number, reason in rejected_rows:
            print(f"Line {line_number}: {reason}")

        print(f"Output saved to: {output}")
