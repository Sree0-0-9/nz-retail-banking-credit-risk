"""Rebuild the fixed, fictional monitoring cohort and interactive view. Python 3.10+."""
from pathlib import Path
import random, sqlite3, csv, json
from itertools import product

root = Path(__file__).resolve().parent
rng = random.Random(317)
db = sqlite3.connect(':memory:')
db.row_factory = sqlite3.Row
db.executescript((root/'monitor.sql').read_text())
months = [f'2026-{m:02}-01' for m in range(1,13)]
products = ['Mortgage','Vehicle','Personal']
regions = ['Auckland','Canterbury','Wellington','Waikato']
rows = []
for i in range(1,2401):
    p = rng.choices(products,[43,27,30])[0]
    r = rng.choices(regions,[41,23,20,16])[0]
    lo,hi = {'Mortgage':(85000,820000),'Vehicle':(12000,63000),'Personal':(5000,28000)}[p]
    bal = rng.randint(lo,hi)
    days = 0
    for m in months:
        chance = {'Mortgage':.018,'Vehicle':.036,'Personal':.058}[p]
        # Deliberate change in one product to create an investigation task.
        if m >= '2026-08' and p == 'Personal':
            chance += .09 if r == 'Auckland' else .025
        if days:
            days = 0 if rng.random() < .44 else min(180,days+30)
        elif rng.random() < chance:
            days = rng.randint(1,29)
        if not days:
            bal -= int(bal*(.004 if p=='Mortgage' else .029))
        rows.append((m,f'LN{i:05}',p,r,bal,days))
db.executemany('INSERT INTO book VALUES(?,?,?,?,?,?)',rows)
series = [dict(r) for r in db.execute('SELECT * FROM risk ORDER BY month,product,region')]
assert len(series)==144 and sum(r['loans'] for r in series)==28800
for p,r in product(products,regions):
    last = None
    for rec in (x for x in series if (x['product'],x['region'])==(p,r)):
        assert 0 <= rec['severe'] <= rec['late'] <= rec['drawn']
        if last is not None:
            assert rec['unknowns']==0 and last+rec['entered']-rec['exited']==rec['overdue']
        last = rec['overdue']
for view in ('movements','risk'):
    data = db.execute(f'SELECT * FROM {view} ORDER BY 1,2,3')
    with (root/(view+'.csv')).open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow([c[0] for c in data.description])
        writer.writerows(data)
(root/'Dashboard.html').write_text((root/'dashboard.template').read_text(encoding='utf8').replace('/*DATA*/',json.dumps(series)),encoding='utf8')
for row in db.execute("SELECT product, sum(loans), sum(drawn), sum(late), sum(entered), sum(exited) FROM risk WHERE month='2026-12-01' GROUP BY product"):
    print(tuple(row))
