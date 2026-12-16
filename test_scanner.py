
import unittest
import ipaddress

from network_info import get_network_info
from network_scanner import check_device


class TestNetworkScanner(unittest.TestCase):

    def test_network_detection(self):
        network = get_network_info()

        self.assertIsNotNone(network)
        self.assertIsInstance(
            network,
            ipaddress.IPv4Network
        )

    def test_invalid_ip_handling(self):
        with self.assertRaises(ValueError):
            ipaddress.ip_address("999.999.999.999")

    def test_localhost_ip(self):
        ip = ipaddress.ip_address("127.0.0.1")

        self.assertTrue(ip.is_loopback)

    def test_private_ip(self):
        ip = ipaddress.ip_address("192.168.1.1")

        self.assertTrue(ip.is_private)


if __name__ == "__main__":
    unittest.main()
