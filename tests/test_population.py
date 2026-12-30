import re
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path


class PopulationTest(unittest.TestCase):
    def test_population_growth(self):
        editorial = Path(__file__).resolve().parents[1] / "doc/topsic-contest000-5.md"
        section = editorial.read_text(encoding="utf-8").split("## 【問題3】", 1)[1]
        query = re.search(r"```sql\n(.*?)\n```", section, re.DOTALL).group(1)

        with closing(sqlite3.connect(":memory:")) as db:
            db.executescript("""
                CREATE TABLE PREFECTURE (PF_CODE TEXT, PF_NAME TEXT);
                CREATE TABLE POPULATION_TRANSITION (
                    PF_CODE TEXT, SURVEY_YEAR INTEGER, TOTAL_AMT INTEGER
                );
                INSERT INTO PREFECTURE VALUES ('01', 'A'), ('02', 'B'), ('03', 'C');
                INSERT INTO POPULATION_TRANSITION VALUES
                    ('01', 2015, 100), ('01', 2020, 100),
                    ('02', 2015, 200), ('02', 2020, 225),
                    ('03', 2015, 300), ('03', 2020, 299);
            """)
            self.assertEqual(db.execute(query).fetchall(), [
                ("02", "B", 200, 225, 113),
                ("01", "A", 100, 100, 100),
            ])
