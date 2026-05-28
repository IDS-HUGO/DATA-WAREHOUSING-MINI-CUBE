DROP TABLE IF EXISTS fact_sales;
DROP TABLE IF EXISTS dim_time;
DROP TABLE IF EXISTS dim_item;
DROP TABLE IF EXISTS dim_location;

CREATE TABLE dim_time (
    time_key INTEGER PRIMARY KEY,
    date_value DATE,
    day_of_month INTEGER,
    month INTEGER,
    quarter INTEGER,
    year INTEGER
);

CREATE TABLE dim_item (
    item_key INTEGER PRIMARY KEY,
    item_name VARCHAR,
    brand VARCHAR,
    category VARCHAR
);

CREATE TABLE dim_location (
    location_key INTEGER PRIMARY KEY,
    city VARCHAR,
    state VARCHAR,
    country VARCHAR
);

CREATE TABLE fact_sales (
    sale_id INTEGER PRIMARY KEY,
    time_key INTEGER,
    item_key INTEGER,
    location_key INTEGER,
    dollars_sold DECIMAL(12, 2),
    units_sold INTEGER
);

COPY dim_time FROM 'data/dim_time.csv' (HEADER TRUE);
COPY dim_item FROM 'data/dim_item.csv' (HEADER TRUE);
COPY dim_location FROM 'data/dim_location.csv' (HEADER TRUE);
COPY fact_sales FROM 'data/fact_sales.csv' (HEADER TRUE);
