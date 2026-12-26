# Task: export orders as CSV

A user can export their orders for a date range.

Acceptance criteria:

1. `export_csv(store, user, start, end)` returns CSV text with a header and the columns `id,customer,amount,date`.
2. Orders placed on `start` and on `end` are both included.
3. A user sees only orders of their own tenant.
4. All tests pass.

Constraints: standard library only. Follow the patterns in `orders/store.py`.
