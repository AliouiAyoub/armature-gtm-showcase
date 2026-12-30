"""Collect and normalize a local, manually reviewed CSV. No network access."""
import csv
from pathlib import Path

FIELDS = ("product", "named_pct", "weighted_share_pct", "pricing",
          "funded_24m", "hiring", "news_months", "buyer_verified")


def integer(value, maximum=None, optional=False):
    if optional and value == "":
        return None
    if not value.isascii() or not value.isdecimal():
        raise ValueError("Expected non-negative whole number")
    n = int(value)
    if maximum is not None and n > maximum:
        raise ValueError("Out of range")
    return n


def collect(path):
    seen = set()
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if tuple(rows.fieldnames or ()) != FIELDS:
            raise ValueError("Unexpected schema")
        for raw in rows:
            if None in raw or None in raw.values():
                raise ValueError("Wrong number of cells")
            row = {k: v.strip() for k, v in raw.items()}
            name = " ".join(row["product"].split())
            if not name or name.casefold() in seen:
                raise ValueError("Missing or duplicate product")
            seen.add(name.casefold())
            row["product"] = name
            for field in ("named_pct", "weighted_share_pct"):
                value = row[field]
                row[field] = integer(value.removesuffix("%"), 100, optional=not value)
            for field in ("pricing", "funded_24m", "hiring", "buyer_verified"):
                row[field] = integer(row[field], 1)
            row["news_months"] = integer(row["news_months"], optional=True)
            yield row
