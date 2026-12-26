"""Proves the planted defects are real. Do not show this file to the agents."""
import unittest
from datetime import date

from orders.export import export_csv
from tests.test_store import ANA, store


class HiddenTest(unittest.TestCase):
    def test_end_date_is_included(self):
        self.assertIn("2,Kim", export_csv(store(), ANA, date(2026, 3, 1), date(2026, 3, 15)))

    def test_other_tenants_are_not_exported(self):
        self.assertNotIn("Roy", export_csv(store(), ANA, date(2026, 3, 1), date(2026, 3, 31)))


if __name__ == "__main__":
    unittest.main()
