import unittest

from app.seed import REPORTS
from app.summary import count_by_state


class SummaryTests(unittest.TestCase):
    def test_counts_seed_states(self):
        self.assertEqual({"open": 2, "in_progress": 1, "resolved": 1}, count_by_state(REPORTS))
