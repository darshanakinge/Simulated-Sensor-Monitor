import csv
import json
import sys
from pathlib import Path
from datetime import datetime

# Get the main project folder
BASE_DIR = Path(__file__).resolve().parent

# Define input and output file paths
DEFAULT_INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"

if len(sys.argv) > 1:
    INPUT_FILE = Path(sys.argv[1])
else:
    INPUT_FILE = DEFAULT_INPUT_FILE
if len(sys.argv) > 1:
    OUTPUT_FILE = BASE_DIR / "output" / "test-processed-data.csv"
    SUMMARY_FILE = BASE_DIR / "output" / "test-summary.json"
else:
    OUTPUT_FILE = BASE_DIR / "output" / "processed-data.csv"
    SUMMARY_FILE = BASE_DIR / "output" / "summary.json"

# Define supported sensor units
SENSOR_UNITS = {
    "voltage": "V",
    "current": "A",
    "temperature": "°C"
}

def validate_record(row, line_number):
    required_fields = [
        "sample_id",
        "timestamp",
        "sensor",
        "value",
        "threshold",
        "status"
    ]

    # Check for missing fields
    for field in required_fields:
        if not row.get(field) or not row[field].strip():
            raise ValueError(
                f"Row {line_number}: Missing {field}"
            )

    # Check sensor type
    sensor = row["sensor"].strip().lower()

    if sensor not in SENSOR_UNITS:
        raise ValueError(
            f"Row {line_number}: Unsupported sensor '{sensor}'"
        )

    # Check numeric values
    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
    except ValueError:
        raise ValueError(
            f"Row {line_number}: Value and threshold must be numeric"
        )

    # Check non-negative values
    if value < 0 or threshold < 0:
        raise ValueError(
            f"Row {line_number}: Values cannot be negative"
        )

    # Check timestamp
    try:
        timestamp = datetime.fromisoformat(
            row["timestamp"].replace("Z", "+00:00")
        )

        if timestamp.tzinfo is None:
            raise ValueError()

    except ValueError:
        raise ValueError(
            f"Row {line_number}: Invalid timezone-aware timestamp"
        )

    # Check status
    if row["status"].strip().lower() not in [
        "open", "pending", "closed"
    ]:
        raise ValueError(
            f"Row {line_number}: Invalid status"
        )

    return sensor, value, threshold

def process_sensor_data():
    processed_records = []
    sample_ids = set()

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_headers = {
            "sample_id", "timestamp", "sensor",
            "value", "threshold", "status"
        }

        if reader.fieldnames is None or set(reader.fieldnames) != required_headers:
            raise ValueError("CSV headers do not match the required interface")

        for line_number, row in enumerate(reader, start=2):

            # Validate the record
            sensor, value, threshold = validate_record(
                row, line_number
            )

            sample_id = row["sample_id"].strip()

            # Check duplicate sample IDs
            if sample_id in sample_ids:
                raise ValueError(
                    f"Row {line_number}: Duplicate sample ID"
                )

            sample_ids.add(sample_id)

            # Compare reading with threshold
            exceeded = value > threshold

            # Create processed record
            processed_record = {
                "sample_id": sample_id,
                "timestamp": row["timestamp"],
                "sensor": sensor,
                "value": value,
                "threshold": threshold,
                "status": row["status"].strip().lower(),
                "unit": SENSOR_UNITS[sensor],
                "threshold_exceeded": exceeded,
                "difference": round(value - threshold, 2)
            }

            processed_records.append(processed_record)

    if not processed_records:
        raise ValueError("Input CSV contains no sensor records")

    return processed_records

def save_processed_data(records):
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "sample_id",
        "timestamp",
        "sensor",
        "value",
        "threshold",
        "status",
        "unit",
        "threshold_exceeded",
        "difference"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(records)

    print("Processed CSV saved successfully!")


def save_summary(records):
    total_records = len(records)

    exceeded_count = sum(
        1 for record in records
        if record["threshold_exceeded"]
    )

    sensor_counts = {}
    status_counts = {}

    for record in records:
        sensor = record["sensor"]
        status = record["status"]

        sensor_counts[sensor] = sensor_counts.get(sensor, 0) + 1
        status_counts[status] = status_counts.get(status, 0) + 1

    summary = {
        "total_records": total_records,
        "threshold_exceeded": exceeded_count,
        "within_threshold": total_records - exceeded_count,
        "sensor_counts": sensor_counts,
        "status_counts": status_counts,
        "sensor_units": SENSOR_UNITS,
        "simulation_only": True
    }

    with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("JSON summary saved successfully!")

def main():
    try:
        print("Starting Sensor Monitor...")
        
        records = process_sensor_data()

        save_processed_data(records)
        save_summary(records)

        print("\nSensor Monitoring Completed!")
        print("Total records:", len(records))

        exceeded = sum(
            1 for record in records
            if record["threshold_exceeded"]
        )

        print("Threshold exceeded:", exceeded)
        print("Within threshold:", len(records) - exceeded)

    except (ValueError, OSError, csv.Error) as error:
        print("\nError:", error)


if __name__ == "__main__":
    main()
