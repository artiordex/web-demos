# 파일명 aggregate.py | 경로 viz/northwind-insights/aggregate.py | 목적 월별 매출 집계 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import csv
import json
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def rows(table):
    with (Path(sys.argv[1]) / f'{table}.csv').open(encoding='utf-8-sig') as source:
        yield from csv.DictReader(source)


categories = {r['Id']: r['CategoryName'] for r in rows('Category')}
products = {r['Id']: categories[r['CategoryId']] for r in rows('Product')}
orders = {r['Id']: (r['OrderDate'][:7], r['ShipCountry']) for r in rows('Orders')}
totals = defaultdict(lambda: [Decimal(0), 0, set()])
for row in rows('OrderDetail'):
    order = row['OrderId']
    quantity = int(row['Quantity'])
    amount = Decimal(row['UnitPrice']) * quantity * (1 - Decimal(row['Discount']))
    # 전체 주문 수는 여러 카테고리에 걸친 주문을 한 번만 집계함
    for category in ('All', products[row['ProductId']]):
        bucket = totals[(*orders[order], category)]
        bucket[0] += amount
        bucket[1] += quantity
        bucket[2].add(order)

data = [[*key, float(amount), units, len(ids)]
        for key, (amount, units, ids) in sorted(totals.items())]
assert sum(r[-1] for r in data if r[2] == 'All') == len(orders)
Path('docs/northwind-insights/data.json').write_text(json.dumps(data, separators=(',', ':')))
