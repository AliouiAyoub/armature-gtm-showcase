"""Rank research priorities and retain review flags."""
import argparse
from pathlib import Path
from collect import collect


def score(row):
    named, share = row["named_pct"], row["weighted_share_pct"]
    gap = None if None in (named, share) else named - share
    flag = "missing" if gap is None else "review" if gap < 0 else "ok"
    points = sum((gap or 0) >= cut for cut in (1, 10, 25, 40))
    age = row["news_months"]
    activity = 0 if age is None or age > 12 else 2 if age < 6 else 1
    capacity = row["pricing"] + row["funded_24m"] + row["hiring"]
    total = points + activity + capacity + row["buyer_verified"]
    return dict(product=row["product"], gap=gap, score=total, flag=flag)


def rank(rows):
    def order(r):
        return (-r["score"], r["gap"] is None, -(r["gap"] or 0), r["product"].casefold())
    return sorted(map(score, rows), key=order)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path,
                        default=Path(__file__).with_name("synthetic.csv"))
    args = parser.parse_args()
    for r in rank(collect(args.file)):
        gap = "unknown" if r["gap"] is None else f"{r['gap']} pp"
        print(f"{r['product']} | {r['score']}/10 | {gap} | {r['flag']}")
