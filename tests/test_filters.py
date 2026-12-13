import unittest

from app.filters import filter_reports
from app.seed import REPORTS


class FilterTests(unittest.TestCase):
    def test_combines_trail_and_state(self):
        matches = filter_reports(REPORTS, state="open", trail="Pine Loop")
        self.assertEqual([1], [report.id for report in matches])

    def test_empty_for_unknown_trail(self):
        self.assertEqual([], filter_reports(REPORTS, trail="Unknown"))

    def test_ignores_spaces_around_filter_values(self):
        matches = filter_reports(REPORTS, state=" open ", trail=" Pine Loop ")
        self.assertEqual([1], [report.id for report in matches])
