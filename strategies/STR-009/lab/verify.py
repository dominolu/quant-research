import csv
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from study import market, signals, CUT
from desk import gate

root = Path(__file__).resolve().parent
with TemporaryDirectory() as folder:
    def check(args, expected):
        output = subprocess.check_output([sys.executable,root/'desk.py',*args.split()],
                                         cwd=folder,text=True).strip()
        print(args,output)
        assert output == expected

    check('ref unknown 0','REFUSED: unknown rule')
    check('ref momentum_3_1 0','REJECT: sealed')
    check('ref momentum_3_1 0','REFUSED: repeat')
    check('ref momentum_1_1 0.15','OPEN: PAPER REVIEW')
    check('ref momentum_2_1 0.15','REFUSED: holdout spent')
    check('gate 100','DRY RUN: eligible')
    check('gate 101','BLOCKED: max 100')
    check('gate 1 --pnl -2000','BLOCKED: account')
    Path(folder,'KILL').touch()
    check('gate 1','BLOCKED: KILL')
    os.chdir(folder)
    Path('KILL').unlink()
    assert gate(1,busy=['DEMO']).startswith('BLOCKED')
    assert gate(1,busy=list('ABCDE')).startswith('BLOCKED')
    assert gate(1,stop=100).startswith('BLOCKED')
    os.chdir(root)
prices = market(1,0)
changed = prices[:CUT-1]+[p*2 for p in prices[CUT-1:]]
count = 0
for (name,a),(other,b) in zip(signals(prices),signals(changed),strict=True):
    assert len(a)==2520 and name==other and a[:CUT]==b[:CUT]
    count += 1
assert count==1000
rows = list(csv.DictReader((root/'results.csv').open()))
assert len(rows)==600
for small,large in zip(rows[::2],rows[1::2]):
    assert small['seed']==large['seed'] and small['edge']==large['edge']
    assert float(small['train']) <= float(large['train'])+1e-10
print('PASS')
