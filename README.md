# CRM Analytics Pipeline

End-to-end CRM analytics project with the following architecture:

Data Sources (CSV / fake API / JSON) -> Python ETL Service -> Data Cleaning + Validation -> PostgreSQL -> Analytics Layer (SQL + Python) -> FastAPI API

## Project Structure

```text
.
├── data/
│   └── sources/
│       ├── customers.csv
│       ├── orders.csv
│       └── fake_api_data.json
├── sql/
│   ├── schema.sql
│   └── analytics_queries.sql
├── src/
│   ├── analytics/
│   │   └── metrics.py
│   ├── api/
│   │   └── main.py
│   ├── etl/
│   │   ├── extract.py
│   │   ├── transform.py
│   │   ├── load.py
│   │   └── pipeline.py
│   ├── models/
│   │   └── schemas.py
│   ├── warehouse/
│   │   ├── db.py
│   │   └── init_db.py
│   └── config.py
├── run_etl.py
├── requirements.txt
└── .env.example
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and update credentials.
4. Make sure PostgreSQL is running and the database exists.

## Initialize Database

```bash
python -m src.warehouse.init_db
```

## Run ETL Pipeline

```bash
python run_etl.py
```

## Start API

```bash
uvicorn src.api.main:app --reload
```

Open docs at: http://127.0.0.1:8000/docs

## API Endpoints

- `GET /health` - service health
- `GET /metrics/revenue-by-month` - monthly revenue and order count
- `GET /metrics/top-customers?limit=5` - highest value customers
- `GET /metrics/channel-performance` - channel-level performance from JSON source
