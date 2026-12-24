"""Security and response tests for the loopback dashboard server."""

import json
import unittest
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from ui.web_server import LocalDashboardServer


class WebServerTests(unittest.TestCase):
    def test_serves_dashboard_and_local_snapshot(self):
        snapshot = {"hostname": "test-device", "process_count": 1, "processes": []}
        server = LocalDashboardServer(lambda: snapshot)
        url = server.start()
        self.assertEqual(urlsplit(url).hostname, "127.0.0.1")
        try:
            with urlopen(url, timeout=3) as response:
                page = response.read().decode("utf-8")
                self.assertEqual(response.status, 200)
                self.assertIn("ProcXFind", page)
                self.assertIn("default-src 'self'", response.headers["Content-Security-Policy"])
                self.assertEqual(response.headers["X-Frame-Options"], "DENY")

            with urlopen(url + "api/snapshot", timeout=3) as response:
                self.assertEqual(json.load(response), snapshot)

            with urlopen(url + "api/health", timeout=3) as response:
                self.assertEqual(json.load(response), {"ok": True, "scope": "loopback"})
        finally:
            server.stop()

    def test_rejects_unexpected_host_header(self):
        server = LocalDashboardServer(lambda: {})
        url = server.start()
        try:
            request = Request(url + "api/snapshot", headers={"Host": "attacker.example"})
            with self.assertRaises(HTTPError) as error:
                urlopen(request, timeout=3)
            self.assertEqual(error.exception.code, 403)
        finally:
            server.stop()


if __name__ == "__main__":
    unittest.main()
