
import socket
import concurrent.futures

from network_info import get_network_info
from exporter import export_results


COMMON_PORTS = [80, 443, 445, 8080]


def check_device(ip):
    """Check whether a device responds on common TCP ports."""

    for port in COMMON_PORTS:
        try:
            with socket.create_connection(
                (str(ip), port),
                timeout=0.5
            ):
                return {
                    "ip": str(ip),
                    "status": "Reachable",
                    "port": port
                }

        except OSError:
            continue

    return None


def scan_network(network):
    """Discover responsive devices on the authorized local network."""

    print("\n" + "=" * 60)
    print("                 NETWORK SCANNER")
    print("=" * 60)

    print(f"Target Network : {network}")
    print("Scan Status    : Running")
    print("-" * 60)

    devices = []

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=30
    ) as executor:

        results = executor.map(
            check_device,
            network.hosts()
        )

        for result in results:
            if result:
                devices.append(result)

                print(
                    f"IP: {result['ip']:<18} "
                    f"Status: {result['status']:<12} "
                    f"Port: {result['port']}"
                )

    print("-" * 60)
    print(f"Responsive Devices: {len(devices)}")
    print("=" * 60)

    return devices


def main():
    network = get_network_info()

    if network is None:
        print("Unable to detect local network.")
        return

    devices = scan_network(network)

    export_results(devices)


if __name__ == "__main__":
    main()
