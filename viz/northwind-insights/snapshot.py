# 파일명 snapshot.py | 경로 viz/northwind-insights/snapshot.py | 목적 공개용 SQLite 표본 생성 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20
import csv
import gzip
import json
import sqlite3
import sys
from decimal import Decimal
from pathlib import Path

# 열 이름 뒤 #은 정수, ~는 실수임 공개 대상 열만 복사함
SCHEMA = {
    'Category': 'Id# CategoryName Description',
    'Product': 'Id# ProductName SupplierId# CategoryId# QuantityPerUnit UnitPrice~ UnitsInStock# UnitsOnOrder# ReorderLevel# Discontinued#',
    'Customer': 'Id CompanyName Country',
    'Shipper': 'Id# CompanyName',
    'Supplier': 'Id# CompanyName Country',
    'Employee': 'Id# Title ReportsTo#',
    'Region': 'Id# RegionDescription',
    'Territory': 'Id TerritoryDescription RegionId#',
    'EmployeeTerritory': 'Id EmployeeId# TerritoryId',
    'OrderStatus': 'Id# StatusName',
    'Orders': 'Id# CustomerId EmployeeId# OrderDate RequiredDate ShippedDate ShipVia# Freight~ ShipCity ShipRegion ShipCountry StatusId#',
    'OrderDetail': 'OrderId# ProductId# UnitPrice~ Quantity# Discount~',
}
OUT = Path(__file__).resolve().parents[2] / 'docs/northwind-insights'


def rows(folder, name):
    with (folder / 'data' / f'{name}.csv').open(encoding='utf-8-sig', newline='') as source:
        yield from csv.DictReader(source)


def snapshot(folder):
    db = sqlite3.connect(':memory:')
    for table, fields in SCHEMA.items():
        columns = fields.split()
        names = [s.rstrip('#~') for s in columns]
        types = [{'#': 'INTEGER', '~': 'REAL'}.get(s[-1], 'TEXT') for s in columns]
        definitions = [f'{k} {t}' for k, t in zip(names, types)]
        if table == 'OrderDetail':
            definitions.append('NetCents INTEGER')
        else:
            definitions[0] += ' PRIMARY KEY'
        db.execute(f"CREATE TABLE {table} ({','.join(definitions)})")

        def values():
            for row in rows(folder, table):
                result = [row[k] or None for k in names]
                if table == 'OrderDetail':
                    cents = Decimal(row['UnitPrice']) * int(row['Quantity']) * (1 - Decimal(row['Discount'])) * 100
                    if cents != int(cents):
                        raise ValueError('Sub-cent amount')
                    result.append(int(cents))
                yield result

        db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' for _ in definitions)})", values())

    coords = json.loads((folder / 'coordinate_cache.json').read_text())
    db.execute('CREATE TABLE City (Place TEXT PRIMARY KEY, Lat REAL, Lon REAL)')
    db.executemany('INSERT INTO City VALUES (?,?,?)', [(k, v['lat'], v['lon']) for k, v in sorted(coords.items())])
    db.executescript("""
    CREATE VIEW Sales AS SELECT o.*, d.ProductId, d.Quantity, d.NetCents, p.CategoryId,
        c.CategoryName, substr(o.OrderDate,1,7) AS mon
        FROM OrderDetail d JOIN Orders o ON o.Id=d.OrderId
        JOIN Product p ON p.Id=d.ProductId JOIN Category c ON c.Id=p.CategoryId;
    CREATE VIEW MonthlyCategorySales AS SELECT mon, CategoryName, SUM(NetCents)/100.0 AS total_sales
        FROM Sales GROUP BY mon, CategoryName;
    CREATE VIEW CategoryOrderCnt_View AS SELECT mon AS ym, CategoryId, COUNT(DISTINCT Id) AS OrderCnt
        FROM Sales GROUP BY mon, CategoryId;
    """)
    expected = {(r['mon'], r['CategoryName']): round(float(r['total_sales'])*100) for r in rows(folder, 'MonthlyCategorySales')}
    actual = {(m, c): round(v*100) for m, c, v in db.execute('SELECT * FROM MonthlyCategorySales')}
    assert len(expected) == 352 and actual == expected
    (OUT / 'northwind.sqlite.gz').write_bytes(gzip.compress(db.serialize(), compresslevel=6, mtime=0))


if __name__ == '__main__':
    snapshot(Path(sys.argv[1]))
