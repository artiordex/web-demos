# 파일명 aggregate.py | 경로 viz/northwind-insights/aggregate.py | 목적 정적 차트 데이터 생성 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import csv
import gzip
import json
import sqlite3
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / 'docs/northwind-insights'


def metrics():
    return [0, 0, 0]  # 매출 센트, 판매 수량, 고유 주문 수


def add(target, cents, quantity):
    target[0] += cents
    target[1] += quantity
    target[2] += 1


class Report:
    def __init__(self):
        self.months = defaultdict(metrics)
        self.cities = defaultdict(metrics)
        self.customers = defaultdict(metrics)
        self.products = defaultdict(metrics)
        self.categories = defaultdict(metrics)
        self.monthly = defaultdict(lambda: defaultdict(metrics))
        self.weekly = defaultdict(lambda: defaultdict(metrics))
        self.by_customer = defaultdict(Counter)
        self.staff = Counter()
        self.shippers = Counter()
        self.regions = Counter()
        self.late = self.pending = self.maximum = 0
        self.minimum = None

    def order(self, order, categories):
        day, week, city, region, buyer, staff, carrier, late, pending = order
        month = day[:7]
        total = units = 0
        for category, (cents, count) in categories.items():
            for bucket in (self.categories, self.monthly[month], self.weekly[week]):
                add(bucket[category], cents, count)
            self.by_customer[buyer][category] += cents
            total += cents
            units += count
        for row in (self.months[month], self.cities[city], self.customers[buyer]):
            add(row, total, units)
        self.staff[staff] += 1
        self.shippers[carrier] += 1
        self.regions[region] += 1
        self.late += late
        self.pending += pending
        self.maximum = max(self.maximum, total)
        self.minimum = total if self.minimum is None else min(self.minimum, total)


def build():
    db = sqlite3.connect(':memory:')
    db.deserialize(gzip.decompress((OUT / 'northwind.sqlite.gz').read_bytes()))
    assert db.execute('PRAGMA integrity_check').fetchone() == ('ok',)
    meta = {}
    for name, query in {
        'products': 'SELECT p.Id,p.ProductName,c.CategoryName,p.UnitsInStock FROM Product p JOIN Category c ON p.CategoryId=c.Id',
        'staff': 'SELECT Id,Title,ReportsTo FROM Employee',
        'buyers': 'SELECT Id,CompanyName FROM Customer',
        'carriers': 'SELECT Id,CompanyName FROM Shipper',
        'cities': 'SELECT Place,Lat,Lon FROM City',
        'tables': "SELECT name FROM sqlite_master WHERE type IN ('table','view') ORDER BY name",
    }.items():
        meta[name] = {k: v for k, *v in db.execute(query)}
    meta['categories'] = [r[0] for r in db.execute('SELECT CategoryName FROM Category ORDER BY Id')]
    orders = {}
    for oid, day, city, region, buyer, staff, carrier, late, pending in db.execute("""
        SELECT Id,OrderDate,ShipCity||', '||ShipCountry,ShipRegion,CustomerId,EmployeeId,ShipVia,
               COALESCE(ShippedDate>RequiredDate,0),ShippedDate IS NULL FROM Orders"""):
        year, week, _ = date.fromisoformat(day).isocalendar()
        assert city in meta['cities'] and buyer in meta['buyers']
        orders[oid] = (day, f'{year}-W{week:02}', city, region, buyer, staff, carrier, late, pending)
    reports = defaultdict(Report)
    by_order = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for oid, pid, cents, quantity in db.execute('SELECT OrderId,ProductId,NetCents,Quantity FROM OrderDetail'):
        category = meta['products'][pid][1]
        row = by_order[oid][category]
        row[0] += cents
        row[1] += quantity
        for year in ('all', orders[oid][0][:4]):
            for key in ('all', category):
                add(reports[year, key].products[pid], cents, quantity)

    # 한 주문에 여러 분류가 있어도 전체 지표는 주문당 한 번만 반영함
    for oid, order in orders.items():
        categories = by_order[oid]
        for year in ('all', order[0][:4]):
            reports[year, 'all'].order(order, categories)
            for key, value in categories.items():
                reports[year, key].order(order, {key: value})

    whole = reports['all', 'all']
    assert len(orders) == 16818 and len(whole.months) == 44
    assert sum(v[0] for v in whole.months.values()) == 45874670227
    assert sum(v[2] for v in whole.months.values()) == len(orders)
    assert sum(v[2] for v in meta['products'].values()) == 3119
    # 원본의 사전 집계 표와 월별·분류별 352개 매출을 대조함
    with Path(__file__).with_name('MonthlyCategorySales.csv').open(encoding='utf-8-sig') as source:
        reference = {(r['mon'], r['CategoryName']): round(float(r['total_sales'])*100)
                     for r in csv.DictReader(source)}
    assert len(reference) == 352
    assert reference == {(month, name): bucket[0]
                         for month, group in whole.monthly.items() for name, bucket in group.items()}
    assert len(reports) == 45
    for report in reports.values():
        for field in (report.cities, report.customers, report.weekly):
            if field is report.weekly:
                assert sum(v[0] for week in field.values() for v in week.values()) == sum(v[0] for v in report.months.values())
            else:
                assert sum(v[2] for v in field.values()) == sum(v[2] for v in report.months.values())
    dest = OUT / 'reports'
    dest.mkdir(exist_ok=True)

    def write(filename, value):
        (dest / filename).write_text(json.dumps(value, separators=(',', ':'), sort_keys=True) + '\n')

    write('meta.json', meta)
    for (year, category), report in reports.items():
        index = ['all', *meta['categories']].index(category)
        assert sum(v[0] for v in report.months.values()) == sum(v[0] for v in report.products.values())
        write(f'{year}-{index}.json', vars(report))


if __name__ == '__main__':
    build()
