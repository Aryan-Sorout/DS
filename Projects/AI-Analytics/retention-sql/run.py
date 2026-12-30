import sqlite3
from random import Random
from pathlib import Path

db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE orders(customer INT, month INT, status TEXT)')
query = Path(__file__).with_name('cohorts.sql').read_text()


def report(last):
    return db.execute(query, {'last_complete_month': last}).fetchall()


db.execute("INSERT INTO orders VALUES (1,0,'void'),(1,1,'paid'),(1,1,'paid')")
assert report(2) == [(1, 0, 1, 1, 100.), (1, 1, 1, 0, 0.)]
db.execute('DELETE FROM orders')
rng = Random(7)
for customer in range(4000):
    first = rng.randrange(12)
    for month in range(first, 12):
        age = month - first
        if age == 0 or rng.random() < (.5 if first < 6 else .35) * .85**age:
            for _ in range(rng.randint(1, 3)):
                db.execute("INSERT INTO orders VALUES (?,?,'paid')", (customer, month))
rows = report(11)
assert sum(r[2] for r in rows if r[1] == 0) == 4000
print('Cohort   M0    M1    M2    M3    M4    M5   (%)')
for m in range(12):
    print(f'{m+1:02}', ''.join(f'{r[-1]:6.1f}' for r in rows if r[0] == m))
