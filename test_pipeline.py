import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from collect import collect, integer
from score import score, rank

DATA = Path(__file__).with_name("synthetic.csv")


class Pipeline(unittest.TestCase):
    def test_ranking(self):
        result = rank(collect(DATA))
        self.assertEqual([r["score"] for r in result], [9, 5, 2, 1])
        self.assertEqual([r["flag"] for r in result], ["ok", "ok", "missing", "review"])

    def test_thresholds(self):
        base = dict(next(collect(DATA)), weighted_share_pct=0)
        for gap, points in [(0, 0), (1, 1), (9, 1), (10, 2), (24, 2),
                            (25, 3), (39, 3), (40, 4)]:
            self.assertEqual(score(dict(base, named_pct=gap))["score"], 5 + points)
        for age, total in [(5, 9), (6, 8), (12, 8), (13, 7), (None, 7)]:
            self.assertEqual(score(dict(base, news_months=age))["score"], total)

    def test_input(self):
        for value in ("-1", "101", "nan", ""):
            with self.assertRaises(ValueError):
                integer(value, 100)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "sample.csv"
            header, first, *_ = DATA.read_text().splitlines()
            path.write_text("\n".join([header, first, first.lower()]))
            with self.assertRaises(ValueError):
                list(collect(path))
