# Warehouse FEFO Picker

**First Expiry, First Out — done right.**

A small Python library for warehouse batch picking where expiry dates decide what leaves the shelf first. Built from real ERP/WMS problems: expired stock getting picked, the same stock promised to two orders, and inventory deducted twice.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-5%20passing-brightgreen)](#tests)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## The problem

In food, pharma and FMCG warehouses, batches expire. If staff pick the newest batch because it is closest to the door, the older batch expires on the shelf. That is direct money loss.

FEFO fixes this: **the batch expiring first is picked first.**

But FEFO alone is not enough. A real system also needs:

| Problem | What goes wrong |
|---|---|
| Expired batch picked | Customer receives expired goods |
| Same stock promised twice | Two orders, one batch, one angry customer |
| Pick confirmed twice | Stock deducted twice, inventory never matches |
| Cancelled order | Stock stays blocked forever |

This project handles all four.

## How it works

```
Add batches  →  Reserve (FEFO)  →  Confirm pick  →  Stock deducted once
                       │
                       └── Release (order cancelled) → stock available again
```

1. **Reserve** — stock is blocked for an order, earliest expiry first. Expired batches are skipped automatically.
2. **Confirm** — warehouse staff physically pick the goods. Stock is deducted exactly once.
3. **Release** — order cancelled? Reservation is freed and the stock can be sold again.

## Quick start

```python
from datetime import date
from fefo_picker import Warehouse

wh = Warehouse()
wh.add_batch("MILK-1L", "B102", qty=50, expiry=date(2027, 1, 20))
wh.add_batch("MILK-1L", "B101", qty=30, expiry=date(2027, 1, 5))   # expires first
wh.add_batch("MILK-1L", "B100", qty=10, expiry=date(2026, 12, 1))  # expired

order = wh.reserve("MILK-1L", 40, today=date(2026, 12, 20))
print(order.picks)
# [('B101', 30), ('B102', 10)]   <- earliest expiry first, expired batch ignored

wh.confirm_pick(order)  # stock deducted once, safely
```

Run the demo:

```bash
python3 fefo_picker.py
```

```
Picks (FEFO): [('B101', 30), ('B102', 10)]
B102 qty: 40 reserved: 0
B101 qty: 0 reserved: 0
B100 qty: 10 reserved: 0
```

## Design decisions

- **Reservation ≠ deduction.** Stock is only deducted when picking is confirmed. Cancelling an order never corrupts inventory.
- **Idempotent confirmation.** Confirming the same pick twice raises an error instead of deducting twice.
- **Expired stock is invisible to picking**, even if it physically sits in the warehouse.
- **No dependencies.** Pure Python standard library, easy to read and extend.

More thinking behind this is in [notes.md](notes.md).

## Project structure

```
warehouse-fefo-picker/
├── fefo_picker.py        # core logic: Batch, Reservation, Warehouse
├── test_fefo_picker.py   # unit tests
├── examples/
│   └── demo.py           # runnable example
├── notes.md              # design notes
└── README.md
```

## Tests

```bash
python3 -m unittest -v
```

```
test_confirm_deducts_once ... ok
test_expired_batch_is_skipped ... ok
test_not_enough_stock ... ok
test_picks_earliest_expiry_first ... ok
test_release_gives_stock_back ... ok
```

## Roadmap

- [ ] Multi-warehouse picking (split an order across warehouses)
- [ ] Partial picks when one warehouse cannot fulfil the full quantity
- [ ] Location-aware picking (zone → rack → bin)
- [ ] REST API version with FastAPI

## About

I build ERP, warehouse and AI workflow systems for businesses in India and the GCC. This repo is a small, clean slice of that world — one real problem, solved properly.

**Geetha K S** · Senior Python Backend Engineer · FastAPI · Enterprise SaaS
[GitHub](https://github.com/Geetz-Tech) · [Kripra's Digital AI](https://kriprasdigitalai.com)

## License

MIT — see [LICENSE](LICENSE).
