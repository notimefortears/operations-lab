# Operations Lab

Five small applications for data validation, inspection and scheduling. All fixtures are fictional. Each directory runs independently without installing packages.

| Project | Try this |
|---|---|
| [Threshold Desk](threshold-desk) | Lower the cutoff from 60% to 55% to recover one missed defect. Compare false alarms. |
| [Service Finder](service-finder) | Search for Umzug and toggle Nur online to narrow down mock municipal services. |
| [Event Ledger](event-ledger) | Replay a CSV batch against SQLite and check that daily totals stay constant. |
| [Rent Check](rent-check) | Find conflicting virtual accounts before importing a rent roll. |
| [Visit Slots](visit-slots) | Change the minimum appointment duration to see which gaps remain usable. |

For either browser demo, run `python -m http.server 8000 --bind 127.0.0.1` from its directory and open http://127.0.0.1:8000. Run `node test.mjs` there to check its model. The Python tools have individual instructions and unittest suites. Intended for demonstration with synthetic data only.
