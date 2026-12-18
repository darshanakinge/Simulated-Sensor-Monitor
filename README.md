# Simulated Sensor Monitor

## 1. Project Overview
The Simulated Sensor Monitor is a Python-based project that reads virtual sensor data from a CSV file, validates the readings, compares them with predefined thresholds, and generates output reports.

This project uses simulated data and does not require physical sensors.

## 2. Technologies Used
- Python
- Visual Studio Code
- CSV files
- JSON files

## 3. Supported Sensors

| Sensor | Unit |
|---|---|
| Voltage | V (Volts) |
| Current | A (Amperes) |
| Temperature | °C (Degrees Celsius) |

## 4. Project Structure

- input: Original datasets and validation template.
- output: Processed sensor data and JSON summary.
- tests: Test input files.
- screenshots: Evidence of program execution.
- sensor_monitor.py: Main Python program.
- ASSUMPTIONS.md: Interface specification and project assumptions.
- README.md: Project documentation.

## 5. How to Run the Project

1. Install Python 3.
2. Open the project folder in Visual Studio Code.
3. Open the VS Code terminal.
4. Run the following command:

   `python sensor_monitor.py`

To use a different test file:

`python sensor_monitor.py tests/normal-test.csv`

## 6. Program Workflow

1. Read sensor readings from the CSV file.
2. Validate the required fields.
3. Check sensor types, timestamps, values and status.
4. Compare readings with their thresholds.
5. Calculate the difference between value and threshold.
6. Generate processed CSV and JSON summary files.

## 7. Output Files

- processed-data.csv: Contains validated and processed sensor readings.
- summary.json: Contains total records, threshold results, sensor counts and status counts.

## 8. Validation Results

Three test cases were performed:

- T01: Normal input – PASS.
- T02: Empty input – PASS.
- T03: Constraint violation – PASS.

## 9. Assumptions

- All sensor data is simulated.
- Voltage, current and temperature units are project assumptions.
- Threshold and sensor value use the same unit.
- A reading exceeds the threshold only when its value is greater than the threshold.
- Original input data is preserved.

## 10. Limitations

- No physical sensors are connected.
- The system processes CSV files locally.
- Only voltage, current and temperature sensors are supported.
- The system is intended for educational and demonstration purposes.