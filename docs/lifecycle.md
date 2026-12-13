# Report lifecycle

Reports start `open`, move `in_progress` when scheduled, and become `resolved` after verification. Priority 1 is routine; 3 is urgent. The fixture intentionally has no write API so reruns have a stable baseline. The source of truth is `app/seed.py`.

Use the board's state selector to compare stages without changing any report data.
