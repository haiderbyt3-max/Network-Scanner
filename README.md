# Network Scanner

A Python-based Network Scanner that automatically detects local IPv4 network information, checks authorized local devices for common TCP port responses, and exports scan results to CSV.

## Features

- Automatic local IPv4 address detection
- Subnet mask and CIDR identification
- Network and broadcast address detection
- Local network device reachability checks
- Concurrent TCP connection checks
- CSV report generation
- Unit testing with Python unittest

## Technologies

- Python 3.12
- Socket Programming
- IP Address Management (`ipaddress`)
- Concurrent Futures
- CSV
- Unittest

## Project Structure

```text
Network-Scanner/
│
├── network_scanner.py
├── network_info.py
├── exporter.py
├── test_scanner.py
├── requirements.txt
├── network_scan_results.csv
├── README.md
├── .gitignore
└── LICENSE
```

## Installation

Clone the repository:

```bash
https://github.com/haiderbyt3-max/Network-Scanner
```

Navigate to the project:

```bash
cd Network-Scanner
```

No third-party dependencies are required.

## Usage

Run the network information and scanning program:

```bash
python network_scanner.py
```

The scanner detects the local IPv4 subnet and checks common TCP ports on devices within the authorized network.

## Export Results

Scan results are automatically exported to:

```text
network_scan_results.csv
```

The CSV report includes IP address, reachability status, and responding port.

## Run Tests

```bash
python -m unittest test_scanner -v
```

## Security & Ethical Use

This project is intended for educational purposes and authorized network administration.

Only scan networks and devices you own or have explicit permission to assess.

## Limitations

- Devices that do not respond on the selected TCP ports may not be detected.
- MAC address identification is not currently implemented.
- Device names are not currently resolved.
- Results represent responsive TCP services, not every connected device.

## Author

Haider Ali

Python Developer | Ethical Cybersecurity Learner

## License

MIT License
