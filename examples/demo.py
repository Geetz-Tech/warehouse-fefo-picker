"""Small demo: FEFO picking with an expired batch in the warehouse."""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from fefo_picker import Warehouse

wh = Warehouse()
wh.add_batch("MILK-1L", "B102", 50, date(2027, 1, 20))
wh.add_batch("MILK-1L", "B101", 30, date(2027, 1, 5))
wh.add_batch("MILK-1L", "B100", 10, date(2026, 12, 1))  # expired, must be skipped

order = wh.reserve("MILK-1L", 40, today=date(2026, 12, 20))
print("Pick list:", order.picks)
wh.confirm_pick(order)
print("Done. Remaining stock:")
for b in wh.batches:
    print(f"  {b.batch_no}: {b.qty} units (expiry {b.expiry})")
