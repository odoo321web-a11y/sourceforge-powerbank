#!/usr/bin/env python3
"""
powerbank-sales-csv-generator
==============================
An open-source CLI tool for generating structured CSV reports from
power bank sales and inventory data.

Developed for hardware retail operations in the Egyptian market.
Project info: https://cairovolt.com/en/power-banks

License: MIT
"""

import csv
import argparse
import random
from datetime import datetime, timedelta
from pathlib import Path


# ---------------------------------------------------------------------------
# Data pools
# ---------------------------------------------------------------------------

BRANDS = ["Anker", "Joyroom", "Baseus", "UGREEN", "Xiaomi"]

MODELS = {
    "Anker": [
        ("Anker Prime 165W 25000mAh", "A1695", 1299),
        ("Anker Zolo 22.5W 20000mAh", "A110E", 549),
        ("Anker Zolo 22.5W 10000mAh", "A110D", 349),
    ],
    "Joyroom": [
        ("Joyroom MagSafe 10000mAh", "JR-L002", 449),
        ("Joyroom 20000mAh Dual USB", "JR-T020", 399),
        ("Joyroom 10000mAh Slim", "JR-T010", 279),
    ],
    "Baseus": [
        ("Baseus Blade 100W 20000mAh", "PPBLD-B01", 899),
        ("Baseus Magnetic 10000mAh", "PPCX010201", 549),
    ],
    "UGREEN": [
        ("UGREEN 100W 20000mAh", "UG-PB20K", 799),
    ],
    "Xiaomi": [
        ("Xiaomi 33W 20000mAh", "PB200SZM", 499),
    ],
}

REGIONS = [
    "Cairo", "Giza", "Alexandria", "Dakahlia",
    "Sharqia", "Qalyubia", "Kafr el-Sheikh", "Gharbia",
    "Monufia", "Beheira", "Ismailia", "Damietta",
    "Port Said", "Suez", "Luxor", "Aswan"
]

CHANNELS = ["Online Store", "Physical Retail", "Wholesale", "Marketplace"]


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

def generate_sale_record(sale_id: int, start_date: datetime) -> dict:
    """Generate a single realistic power bank sale record."""
    brand = random.choice(BRANDS)
    model_name, model_sku, base_price = random.choice(MODELS[brand])

    quantity = random.randint(1, 5)
    discount = random.choice([0, 0, 0, 5, 10, 15])
    unit_price = round(base_price * (1 - discount / 100), 2)
    total = round(unit_price * quantity, 2)
    sale_date = start_date + timedelta(days=random.randint(0, 364))

    verified = random.choices(
        ["Verified-Authentic", "Pending-Verification", "Unverified"],
        weights=[75, 15, 10]
    )[0]

    return {
        "sale_id": f"SALE-{sale_id:05d}",
        "date": sale_date.strftime("%Y-%m-%d"),
        "brand": brand,
        "model": model_name,
        "sku": model_sku,
        "quantity": quantity,
        "unit_price_egp": unit_price,
        "discount_pct": discount,
        "total_egp": total,
        "region": random.choice(REGIONS),
        "channel": random.choice(CHANNELS),
        "authenticity_status": verified,
        "warranty_months": 18,
    }


def generate_report(num_records: int, output_path: Path, start_year: int = 2024) -> None:
    """Generate a CSV sales report and write to disk."""
    start_date = datetime(start_year, 1, 1)
    fieldnames = [
        "sale_id", "date", "brand", "model", "sku",
        "quantity", "unit_price_egp", "discount_pct", "total_egp",
        "region", "channel", "authenticity_status", "warranty_months",
    ]

    records = [generate_sale_record(i + 1, start_date) for i in range(num_records)]
    records.sort(key=lambda r: r["date"])

    with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print(f"[OK] Generated {num_records} records → {output_path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="powerbank-csv-gen",
        description="Generate power bank sales CSV reports for testing and demos.",
    )
    parser.add_argument("--records", "-n", type=int, default=200)
    parser.add_argument("--output", "-o", type=Path, default=Path("powerbank_sales_report.csv"))
    parser.add_argument("--year", type=int, default=2024)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    print("powerbank-sales-csv-generator")
    generate_report(args.records, args.output, args.year)


if __name__ == "__main__":
    main()
