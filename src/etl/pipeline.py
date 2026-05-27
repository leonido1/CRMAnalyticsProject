from src.etl.extract import extract_all_sources
from src.etl.load import load_to_postgres
from src.etl.transform import clean_and_validate
from src.warehouse.init_db import initialize_database


def run_pipeline() -> None:
    initialize_database()
    raw_datasets = extract_all_sources()
    clean_datasets = clean_and_validate(raw_datasets)
    load_to_postgres(clean_datasets)
