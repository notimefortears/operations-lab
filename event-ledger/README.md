# event-ledger

Transactional SQLite pipeline for daily usage totals. Replaying a batch is safe. A conflicting ID rolls back the entire batch. Try running twice with an optional second argument ledger.db for persistence. Dates represent UTC calendar days.

From this directory with Python 3.11+ run:

```sh
python app.py demo.csv
python -m unittest -v
```

Use the header in demo.csv for your own fixtures. All examples are synthetic.
