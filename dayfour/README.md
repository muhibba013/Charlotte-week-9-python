# Week 9 Class 4: Drilling Telemetry Parser

## Project Overview

This project involves building a reusable Python script to parse, validate, and normalize synthetic raw drilling telemetry records.

The parser reads telemetry data from a supplied text file, validates each record, converts engineering measurements into standardized units, and exports valid records into a cleaned CSV file.

Invalid records are rejected with descriptive error messages and their original source line numbers.

## Project Objectives

The project implements the following:

1. Split raw telemetry records using the pipe (`|`) delimiter and validate the required seven fields.
2. Validate required fields and numeric pressure and temperature readings.
3. Convert pressure from PSI to kPa and temperature from Fahrenheit to Celsius.
4. Return validated records using standardized dictionary keys.
5. Read the source file using Python's `with open()` and `enumerate()`.
6. Handle invalid records using `try/except ValueError`.
7. Write valid records into a CSV file using `csv.DictWriter`.

Additional validation includes ISO timestamp validation, non-negative pressure checks, finite numeric readings, and case-insensitive status validation.

## Input Format

Each telemetry record follows this structure:

`well_id|timestamp|pressure|pressure_unit|temperature|temperature_unit|status`

Supported values:

- Pressure units: PSI and kPa.
- Temperature units: F and C.
- Status values: ACTIVE and OFFLINE.

Timestamps must follow ISO format.

## Engineering Unit Conversions

**Pressure conversion:**

- PSI to kPa: pressure × 6.8947572932.
- kPa values remain unchanged.

**Temperature conversion:**

- Fahrenheit to Celsius: (temperature − 32) × 5/9.
- Celsius values remain unchanged.

Converted measurements are rounded to two decimal places.

## Project Files

- `student_telemetry_parser.py` – Main telemetry parsing and validation script.
- `test_student_telemetry_parser.py` – Unit tests for the parser.
- `drilling_telemetry_raw.txt` – Original synthetic telemetry input supplied for the exercise.
- `outputs/normalized_telemetry.csv` – Generated cleaned telemetry output.

## How to Run the Project

Ensure Python is installed and the supplied input file is in the project directory.

Navigate into the project directory:

```bash
cd dayfour
```

Run the telemetry parser:

```bash
python student_telemetry_parser.py
```

Run the unit tests:

```bash
python -m unittest discover -v
```

## Execution Results

The parser was successfully executed against the supplied synthetic telemetry data.

| Result | Count |
|---|---:|
| Valid records processed | 6 |
| Rejected records | 6 |
| Total unit tests passed | 8 |
| Unit tests failed | 0 |

The rejected records included invalid numeric values, missing fields, unsupported pressure units, incorrect field counts, and negative pressure readings.

The cleaned CSV contains only validated records and uses the required five-column structure:

`well_id,timestamp,pressure_kpa,temperature_c,status`

## Testing

Eight unit tests were executed successfully.

The tests covered:

- Successful PSI and Fahrenheit conversion.
- Successful kPa and Celsius conversion.
- Invalid numeric values.
- Missing fields.
- Unsupported pressure units.
- Invalid ISO timestamps.
- Invalid status values.
- CSV processing, record counts, and source line-number reporting.

**Test result: 8 tests passed, 0 failures.**

## Conclusion

The project successfully demonstrates Python file handling, data validation, exception handling, engineering unit conversion, CSV processing, and unit testing.

The parser preserves the original source telemetry data and separates valid records from rejected records without inventing replacement measurements.