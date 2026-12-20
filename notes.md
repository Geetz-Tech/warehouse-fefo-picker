# Notes

Things I kept in mind while writing this:

1. Reservation and deduction are two different steps. If we deduct at order time and the order gets cancelled, stock numbers become wrong.
2. Expired stock should never be picked, even if it is physically sitting in the warehouse.
3. Confirming a pick twice should not deduct twice. Small check, big headache saved.

Next I want to try: multi-warehouse picking and partial picks when one warehouse does not have full quantity.
