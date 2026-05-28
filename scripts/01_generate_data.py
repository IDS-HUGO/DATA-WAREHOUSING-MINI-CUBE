from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RNG = np.random.default_rng(42)


def build_dim_time() -> pd.DataFrame:
    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    dim_time = pd.DataFrame({
        "time_key": np.arange(1, len(dates) + 1, dtype=np.int32),
        "date_value": dates,
        "day_of_month": dates.day.astype(np.int16),
        "month": dates.month.astype(np.int16),
        "quarter": dates.quarter.astype(np.int16),
        "year": dates.year.astype(np.int16),
    })
    return dim_time


def build_dim_item() -> pd.DataFrame:
    categories = ["Electronics", "Home", "Sports", "Office", "Beauty", "Grocery"]
    brand_pool = [f"Brand_{index:02d}" for index in range(1, 11)]

    rows = []
    for item_key in range(1, 51):
        category = categories[(item_key - 1) % len(categories)]
        brand = brand_pool[(item_key * 3) % len(brand_pool)]
        rows.append({
            "item_key": item_key,
            "item_name": f"Item_{item_key:02d}_{category[:3].upper()}",
            "brand": brand,
            "category": category,
        })

    return pd.DataFrame(rows)


def build_dim_location() -> pd.DataFrame:
    location_rows = [
        ("Quito", "Pichincha", "Ecuador"),
        ("Guayaquil", "Guayas", "Ecuador"),
        ("Cuenca", "Azuay", "Ecuador"),
        ("Manta", "Manabi", "Ecuador"),
        ("Loja", "Loja", "Ecuador"),
        ("Ambato", "Tungurahua", "Ecuador"),
        ("Ibarra", "Imbabura", "Ecuador"),
        ("Machala", "El Oro", "Ecuador"),
        ("Santo Domingo", "Santo Domingo", "Ecuador"),
        ("Esmeraldas", "Esmeraldas", "Ecuador"),
        ("Lima", "Lima", "Peru"),
        ("Arequipa", "Arequipa", "Peru"),
        ("Cusco", "Cusco", "Peru"),
        ("Trujillo", "La Libertad", "Peru"),
        ("Piura", "Piura", "Peru"),
        ("Chiclayo", "Lambayeque", "Peru"),
        ("Ica", "Ica", "Peru"),
        ("Huancayo", "Junin", "Peru"),
        ("Tacna", "Tacna", "Peru"),
        ("Tarapoto", "San Martin", "Peru"),
        ("Bogota", "Cundinamarca", "Colombia"),
        ("Medellin", "Antioquia", "Colombia"),
        ("Cali", "Valle del Cauca", "Colombia"),
        ("Barranquilla", "Atlantico", "Colombia"),
        ("Cartagena", "Bolivar", "Colombia"),
        ("Bucaramanga", "Santander", "Colombia"),
        ("Pereira", "Risaralda", "Colombia"),
        ("Manizales", "Caldas", "Colombia"),
        ("Santa Marta", "Magdalena", "Colombia"),
        ("Pasto", "Narino", "Colombia"),
    ]

    rows = []
    for location_key, (city, state, country) in enumerate(location_rows, start=1):
        rows.append({
            "location_key": location_key,
            "city": city,
            "state": state,
            "country": country,
        })

    return pd.DataFrame(rows)


def build_fact_sales(dim_time: pd.DataFrame, dim_item: pd.DataFrame, dim_location: pd.DataFrame) -> pd.DataFrame:
    n_rows = 10_000
    time_keys = RNG.integers(1, len(dim_time) + 1, size=n_rows)
    item_keys = RNG.integers(1, len(dim_item) + 1, size=n_rows)
    location_keys = RNG.integers(1, len(dim_location) + 1, size=n_rows)

    item_lookup = dim_item.set_index("item_key")
    location_lookup = dim_location.set_index("location_key")
    time_lookup = dim_time.set_index("time_key")

    item_categories = item_lookup.loc[item_keys, "category"].to_numpy()
    item_brands = item_lookup.loc[item_keys, "brand"].to_numpy()
    countries = location_lookup.loc[location_keys, "country"].to_numpy()
    months = time_lookup.loc[time_keys, "month"].to_numpy()

    category_factor_map = {
        "Electronics": 1.45,
        "Home": 1.00,
        "Sports": 1.18,
        "Office": 0.92,
        "Beauty": 0.78,
        "Grocery": 0.88,
    }
    country_factor_map = {
        "Ecuador": 1.00,
        "Peru": 1.08,
        "Colombia": 1.12,
    }
    brand_strength = {brand: 1.0 + (index % 5) * 0.05 for index, brand in enumerate(sorted(dim_item["brand"].unique()))}

    category_factor = np.array([category_factor_map[value] for value in item_categories], dtype=np.float64)
    country_factor = np.array([country_factor_map[value] for value in countries], dtype=np.float64)
    brand_factor = np.array([brand_strength[value] for value in item_brands], dtype=np.float64)
    seasonality = 1.0 + 0.18 * np.sin((months - 1) / 12.0 * 2.0 * np.pi) + 0.05 * np.cos((months - 1) / 12.0 * 2.0 * np.pi)

    units_lam = 2.5 * category_factor * country_factor * seasonality
    units_sold = RNG.poisson(lam=units_lam).astype(np.int32) + 1

    base_price = RNG.lognormal(mean=3.0, sigma=0.35, size=n_rows)
    dollars_sold = base_price * units_sold * category_factor * country_factor * brand_factor
    dollars_sold *= RNG.lognormal(mean=0.0, sigma=0.22, size=n_rows)
    dollars_sold = np.round(dollars_sold, 2)

    fact_sales = pd.DataFrame({
        "sale_id": np.arange(1, n_rows + 1, dtype=np.int32),
        "time_key": time_keys.astype(np.int32),
        "item_key": item_keys.astype(np.int32),
        "location_key": location_keys.astype(np.int32),
        "dollars_sold": dollars_sold.astype(np.float64),
        "units_sold": units_sold,
    })
    return fact_sales


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    dim_time = build_dim_time()
    dim_item = build_dim_item()
    dim_location = build_dim_location()
    fact_sales = build_fact_sales(dim_time, dim_item, dim_location)

    dim_time.to_csv(DATA_DIR / "dim_time.csv", index=False)
    dim_item.to_csv(DATA_DIR / "dim_item.csv", index=False)
    dim_location.to_csv(DATA_DIR / "dim_location.csv", index=False)
    fact_sales.to_csv(DATA_DIR / "fact_sales.csv", index=False)

    print("CSVs generados en:")
    for filename in ["dim_time.csv", "dim_item.csv", "dim_location.csv", "fact_sales.csv"]:
        print(f"- {DATA_DIR / filename}")
    print("\nFilas generadas:")
    print(f"- dim_time: {len(dim_time)}")
    print(f"- dim_item: {len(dim_item)}")
    print(f"- dim_location: {len(dim_location)}")
    print(f"- fact_sales: {len(fact_sales)}")


if __name__ == "__main__":
    main()
