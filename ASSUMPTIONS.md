# Sensor Monitor – Interface Specification

## 1. Project Overview
This project simulates a sensor monitoring system using Python. It reads sensor data from a CSV file, validates the readings, compares them with predefined thresholds, and generates processed output files.

## 2. Sensor Interface

The system supports the following virtual sensors:

| Sensor | Measurement | Unit |
|---|---|---|
| voltage | Voltage reading | V (Volts) |
| current | Current reading | A (Amperes) |
| temperature | Temperature reading | °C (Degrees Celsius) |

**Note:** These units are project assumptions because the supplied data dictionary does not specify physical units.

## 3. Input Data Fields

- sample_id: Unique identifier for each reading.
- timestamp: Date and time of the reading.
- sensor: Name of the sensor.
- value: Measured sensor value.
- threshold: Maximum permitted value for comparison.
- status: Record status (open, pending, or closed).

## 4. Interface Rules

1. The input file must be in CSV format.
2. All six required column names must be present.
3. Sensor names must be voltage, current, or temperature.
4. Values and thresholds must be numeric and non-negative.
5. Each sample_id must be unique and non-empty.
6. The timestamp must be valid ISO 8601 date/time.
7. The threshold and measured value must use the same unit for a given sensor.

## 5. Threshold Checking

- If value is greater than threshold, the reading is marked as threshold exceeded.
- If value is less than or equal to threshold, the reading is marked as within threshold.
- The original status field is preserved.

## 6. Project Assumptions

- All sensor readings are simulated.
- Voltage is measured in V.
- Current is measured in A.
- Temperature is measured in °C.
- Threshold uses the same unit as the corresponding sensor reading.
- The system works locally using CSV files and Python.
- No physical sensors or internet connection are required.