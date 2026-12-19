"""Synthetic streaming catalog additions, one row per title."""
import sqlite3
import unittest
from random import Random


def sample():
    rng = Random(52)
    for i in range(900):
        year = 2023 + i // 300
        kind = "Series" if rng.random() < (year - 2020) / 10 else "Movie"
        lag = rng.choice([0, 0, 1, 2] if kind == "Series" else [0, 1, 3, 5])
        yield i, kind, year - lag, year


def report(rows):
    with sqlite3.connect(":memory:") as db:
        db.execute("""CREATE TABLE titles(
            id INTEGER PRIMARY KEY, kind TEXT NOT NULL CHECK(kind IN ('Series','Movie')),
            released INTEGER NOT NULL, added INTEGER NOT NULL CHECK(added >= released))""")
        db.executemany("INSERT INTO titles VALUES (?,?,?,?)", rows)
        return db.execute("""
            SELECT added, COUNT(*), SUM(kind='Series'),
                   ROUND(100.0 * AVG(kind='Series'), 1),
                   ROUND(100.0 * AVG(released=added), 1)
            FROM titles GROUP BY added ORDER BY added
        """).fetchall()


class Checks(unittest.TestCase):
    def test_year_and_denominator(self):
        rows = [(1, "Movie", 2010, 2024), (2, "Series", 2024, 2024)]
        self.assertEqual(report(rows), [(2024, 2, 1, 50, 50)])

    def test_duplicate(self):
        with self.assertRaises(sqlite3.IntegrityError):
            report([(1, "Movie", 2020, 2022)] * 2)

    def test_future_release(self):
        with self.assertRaises(sqlite3.IntegrityError):
            report([(1, "Series", 2025, 2024)])

    def test_totals(self):
        self.assertEqual([r[1] for r in report(sample())], [300] * 3)


if __name__ == "__main__":
    print("Year | Titles | Series | Series % | Same-year %")
    for row in report(sample()):
        print(*row, sep=" | ")
