CREATE TABLE IF NOT EXISTS dim_customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    signup_date DATE NOT NULL,
    country TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS fact_orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES dim_customers(customer_id),
    order_date DATE NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    currency TEXT NOT NULL,
    status TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS fact_crm_events (
    event_id TEXT PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES dim_customers(customer_id),
    event_type TEXT NOT NULL,
    channel TEXT NOT NULL,
    event_time TIMESTAMP NOT NULL
);
