
import socket
import ipaddress


def get_network_info():
    """Automatically detect local IPv4 network information."""

    try:
        hostname = socket.gethostname()

        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("192.0.2.1", 80))
            local_ip = sock.getsockname()[0]

        # Detect network details
        ip = ipaddress.ip_address(local_ip)

        # Determine local subnet using Windows routing information
        import subprocess

        result = subprocess.run(
            ["ipconfig"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )

        subnet_mask = None
        lines = result.stdout.splitlines()

        for i, line in enumerate(lines):
            if local_ip in line:
                for nearby_line in lines[i:i+12]:
                    if "Subnet Mask" in nearby_line:
                        subnet_mask = nearby_line.split(":")[-1].strip()
                        break
                break

        if not subnet_mask:
            raise ValueError("Could not detect subnet mask.")

        interface = ipaddress.ip_interface(
            f"{local_ip}/{subnet_mask}"
        )

        network = interface.network

        print("\n" + "=" * 55)
        print("             LOCAL NETWORK INFORMATION")
        print("=" * 55)

        print(f"Hostname       : {hostname}")
        print(f"Local IP       : {local_ip}")
        print(f"IP Version     : IPv{ip.version}")
        print(f"Private IP     : {ip.is_private}")
        print(f"Subnet Mask    : {interface.netmask}")
        print(f"Network        : {network.network_address}")
        print(f"Broadcast      : {network.broadcast_address}")
        print(f"Prefix Length  : /{network.prefixlen}")

        print("=" * 55)

        return network

    except (OSError, ValueError) as error:
        print(f"Network Error: {error}")
        return None


if __name__ == "__main__":
    get_network_info()
