"""Local dry run. One final evaluation per synthetic dataset."""
import argparse
import sqlite3
from pathlib import Path

from study import CUT, market, signals, judge, evaluate


def referee(idea, edge):
    prices = market(1, edge)
    menu = {f'{name}_{side}': [side*x for x in pos]
            for i,(name,pos) in zip(range(10),signals(prices)) for side in (1,-1)}
    if idea not in menu:
        return 'REFUSED: unknown rule'
    pos = menu[idea]

    def net(start, end):
        return [pos[i]*(prices[i]/prices[i-1]-1)
                - .0002*abs(pos[i]-pos[i-1]) for i in range(start,end)]

    with sqlite3.connect('audit.sqlite') as db:
        db.execute('CREATE TABLE IF NOT EXISTS trials (edge REAL, idea TEXT, verdict TEXT, PRIMARY KEY(edge,idea))')
        db.execute('BEGIN IMMEDIATE')
        if db.execute("SELECT 1 FROM trials WHERE edge=? AND verdict LIKE 'OPEN%'", (edge,)).fetchone():
            return 'REFUSED: holdout spent'
        if db.execute('SELECT 1 FROM trials WHERE edge=? AND idea=?',(edge,idea)).fetchone():
            return 'REFUSED: repeat'
        summary = judge([0.]+net(1,CUT),20)
        verdict = 'REJECT: sealed'
        if summary['judge']:
            result = evaluate(net(CUT,len(prices)),summary)
            verdict = 'OPEN: PAPER REVIEW' if result['both'] else 'OPEN: REJECT'
        db.execute('INSERT INTO trials VALUES (?,?,?)',(edge,idea,verdict))
    return verdict


def gate(qty, pnl=0, busy=(), entry=100, stop=98, equity=100000):
    if Path('KILL').exists():
        return 'BLOCKED: KILL'
    if pnl*100 <= -2*equity or len(set(busy)) >= 5 or 'DEMO' in busy:
        return 'BLOCKED: account'
    if not 0 < stop < entry:
        return 'BLOCKED: stop'
    limit = min(equity//(200*(entry-stop)), equity//(10*entry))
    if not 0 < qty <= limit:
        return f'BLOCKED: max {limit}'
    return 'DRY RUN: eligible'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(required=True,dest='command')
    ref = commands.add_parser('ref')
    ref.add_argument('idea')
    ref.add_argument('edge', type=float, choices=[0.,.15])
    risk = commands.add_parser('gate')
    risk.add_argument('qty',type=int)
    risk.add_argument('--pnl',type=int,default=0)
    args = parser.parse_args()
    if args.command == 'ref':
        print(referee(args.idea,args.edge))
    else:
        print(gate(args.qty,args.pnl))
