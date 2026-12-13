import json
import unittest

from app.routes import application


class RouteTests(unittest.TestCase):
    def request(self, path, query=""):
        result = {}
        def start_response(status, headers):
            result.update(status=status, headers=dict(headers))
        result["body"] = b"".join(
            application({"PATH_INFO": path, "QUERY_STRING": query}, start_response)
        )
        return result

    def test_report_route_serializes_matching_rows(self):
        result = self.request("/api/reports", "state=resolved")
        self.assertEqual("200 OK", result["status"])
        self.assertEqual([2], [report["id"] for report in json.loads(result["body"])["reports"]])

    def test_board_contains_state_selector(self):
        self.assertIn(b'id="state"', self.request("/")["body"])

    def test_unknown_path(self):
        self.assertEqual("404 Not Found", self.request("/missing")["status"])
