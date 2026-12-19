import csv
import json
import re
import sys
from collections import Counter
from decimal import Decimal


def audit(rows):
    rows = [{k: v.strip() for k, v in row.items()} for row in rows]
    counts = Counter(r["account"] for r in rows)
    for line, row in enumerate(rows, 2):
        issues = []
        if not row["tenant"] or not row["account"]:
            issues.append("missing identifier")
        if counts[row["account"]] > 1:
            issues.append("account collision")
        amount = row["rent"].replace(",", ".")
        if not re.fullmatch(r"[0-9]+([.][0-9]{1,2})?", amount) or Decimal(amount) <= 0:
            issues.append("invalid amount")
        if issues:
            yield dict(line=line, review=issues)
        else:
            yield dict(line=line, tenant=row["tenant"], account=row["account"],
                       cents=int(Decimal(amount) * 100))


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig") as file:
        print(json.dumps(list(audit(csv.DictReader(file, delimiter=";"))), indent=2))
