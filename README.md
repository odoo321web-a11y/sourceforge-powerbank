# powerbank-sales-csv-generator

**An open-source CLI tool for generating structured CSV reports from power bank sales and inventory data.**

Originally developed for internal reporting at a hardware electronics lab in Egypt, and released publicly to help small and medium retailers standardize their data exports.

---

## Why This Tool Exists

Managing inventory for fast-charging power banks across multiple sales channels — online store, physical retail, wholesale — generates messy, inconsistent data. This tool provides a clean, reproducible way to generate structured CSV files that can be imported into Excel, Google Sheets, or any BI tool.

If you want to see the kind of product catalog this schema was designed around, browse the [power banks section](https://cairovolt.com/en/power-banks) that inspired the original data structure.

---

## Features

- Synthetic data generation for demos and testing (no real customer data required).
- Realistic Egyptian market data — all 27 governorates included as sales regions.
- Multi-brand support: Anker, Joyroom, Baseus, UGREEN, Xiaomi.
- Authenticity status column — flags items as `Verified-Authentic`, `Pending-Verification`, or `Unverified`.
- 18-month warranty tracking built in.
- UTF-8-SIG encoding — Arabic characters display correctly in Excel without BOM issues.
- Fully CLI-driven with `argparse`.

---

## Installation

No external dependencies. Pure Python 3.7+.

```bash
git clone https://sourceforge.net/p/powerbank-csv-gen/code/
cd powerbank-csv-gen
python generate_sales_csv.py --help
```

---

## Usage

```bash
# Basic: 200 records, default output
python generate_sales_csv.py

# Custom record count and output file
python generate_sales_csv.py --records 1000 --output q2_2025_sales.csv

# Specify starting year
python generate_sales_csv.py --records 500 --year 2024 --output annual_2024.csv
```

---

## Output Schema

| Column | Type | Description |
|---|---|---|
| `sale_id` | string | Unique identifier (e.g. `SALE-00042`) |
| `date` | date | `YYYY-MM-DD` |
| `brand` | string | Anker, Joyroom, etc. |
| `model` | string | Full product model name |
| `sku` | string | Manufacturer SKU |
| `quantity` | int | Units sold |
| `unit_price_egp` | float | Price in Egyptian Pounds |
| `discount_pct` | int | Discount percentage |
| `total_egp` | float | Total sale value |
| `region` | string | Egyptian governorate |
| `channel` | string | Sales channel |
| `authenticity_status` | string | Hardware verification status |
| `warranty_months` | int | Warranty period |

---

## Background: The Authenticity Problem

The `authenticity_status` column exists because a significant percentage of power banks sold through informal Egyptian retail channels are counterfeit units that fail to deliver their advertised capacity — and can be dangerous under load.

The `Unverified` flag prompts the retailer to cross-check the serial number before fulfilling the order. For more context on how to identify these products, see this [counterfeit detection guide](https://cairovolt.com/en/blog/how-to-spot-fake-chargers-7-tests).

---

## Contributing

Pull requests welcome. Open an issue first for major changes.

---

## License

MIT
