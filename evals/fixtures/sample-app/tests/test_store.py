import unittest
from datetime import date

from orders.store import NotFound, Order, OrderStore, User

ANA, BO = User("ana", "acme"), User("bo", "globex")


def store() -> OrderStore:
    return OrderStore([
        Order(1, "acme", "Lee", 1250, date(2026, 3, 1)),
        Order(2, "acme", "Kim", 900, date(2026, 3, 15)),
        Order(3, "globex", "Roy", 4000, date(2026, 3, 20)),
    ])


class StoreTest(unittest.TestCase):
    def test_list_returns_only_own_tenant(self):
        self.assertEqual([o.id for o in store().list(ANA)], [1, 2])

    def test_get_hides_other_tenants(self):
        with self.assertRaises(NotFound):
            store().get(BO, 1)

    def test_add_rejects_duplicates(self):
        with self.assertRaises(ValueError):
            store().add(Order(1, "acme", "Lee", 1, date(2026, 3, 1)))


if __name__ == "__main__":
    unittest.main()
