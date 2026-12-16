
import csv


def export_results(devices, filename="network_scan_results.csv"):
    """Export discovered devices to a CSV file."""

    if not devices:
        print("No devices available to export.")
        return

    fields = ["ip", "status", "port"]

    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(devices)

        print(f"\nResults successfully exported to {filename}")

    except OSError as error:
        print(f"Export error: {error}")
