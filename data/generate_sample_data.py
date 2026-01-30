"""
Generate sample test data files.

Run this script to create sample Excel files for import testing:
    python tests/data/generate_sample_data.py
"""

import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path


def generate_sample_stream_data(num_rows: int = 20) -> pd.DataFrame:
    """Generate sample WhatNot stream sales data."""

    # Sample product names
    products = [
        "Marshall D. Teach (AA) OP09-093",
        "Monkey D. Luffy - Gear 5 Alt Art",
        "Random Asian Pack",
        "Mega Evolution Booster Bundle",
        "Pokemon ETB - Prismatic Evolutions",
        "One Piece Booster Pack OP09",
        "Charizard VMAX #074",
        "Pikachu Illustrator Promo",
    ]

    # Sample buyers
    buyers = [
        "pokemonfan123",
        "cardcollector99",
        "tcg_master",
        "anime_lover",
        "rare_hunter",
    ]

    # Generate data
    import random
    random.seed(42)  # For reproducibility

    base_date = datetime(2025, 1, 15)

    data = []
    for i in range(num_rows):
        product = random.choice(products)
        quantity = random.randint(1, 3)
        gross_price = round(random.uniform(10, 100), 2)
        discount = round(random.uniform(0, gross_price * 0.1), 2)
        fees = round(gross_price * 0.12, 2)  # ~12% platform fees
        net_earnings = round(gross_price - discount - fees, 2)

        data.append({
            "Date": base_date + timedelta(minutes=i * 5),
            "Item Name": product,
            "Quantity": quantity,
            "Buyer": random.choice(buyers),
            "Gross Sale Price": gross_price,
            "Discount": discount,
            "WhatNot Commission": round(fees * 0.5, 2),
            "WhatNot Fee": round(fees * 0.3, 2),
            "Payment Processing Fee": round(fees * 0.2, 2),
            "Net Earnings": net_earnings,
        })

    return pd.DataFrame(data)


def main():
    """Generate all sample data files."""
    data_dir = Path(__file__).parent

    # Generate stream data
    stream_df = generate_sample_stream_data(20)
    stream_path = data_dir / "sample_stream.xlsx"
    stream_df.to_excel(stream_path, index=False, sheet_name="Sales")
    print(f"Created: {stream_path}")

    # Generate a second stream for multi-show testing
    stream_df2 = generate_sample_stream_data(15)
    stream_df2["Date"] = stream_df2["Date"] + timedelta(days=7)
    stream_path2 = data_dir / "sample_stream_2.xlsx"
    stream_df2.to_excel(stream_path2, index=False, sheet_name="Sales")
    print(f"Created: {stream_path2}")

    print("\nSample data files generated successfully!")


if __name__ == "__main__":
    main()
