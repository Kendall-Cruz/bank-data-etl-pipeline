import sqlite3
from src.config import (
    URL, EXCHANGE_CSV_PATH, OUTPUT_CSV_PATH, 
    DATABASE_PATH, TABLE_NAME, TABLE_ATTRIBUTES
)
from src.extract import extract
from src.transform import transform
from src.load import load_to_csv, load_to_db
from src.utils import log_progress, run_query

def main():
    # 0. Start Logging
    log_progress("Preliminaries complete. Initiating ETL process")

    # 1. Extraction Phase
    extracted_df = extract(URL, TABLE_ATTRIBUTES)

    # 2. Transformation Phase
    transformed_df = transform(extracted_df, EXCHANGE_CSV_PATH)

    # Print output for verification
    print(transformed_df)
    print("\nQuiz answer (MC_EUR_Billion[4]):")
    print(transformed_df['MC_EUR_Billion'][4])

    # 3. Load to CSV
    load_to_csv(transformed_df, OUTPUT_CSV_PATH)

    # 4. Load to Database
    log_progress("SQL Connection initiated")
    sql_connection = sqlite3.connect(DATABASE_PATH)

    load_to_db(transformed_df, sql_connection, TABLE_NAME)

    # 5. Queries Execution
    query_1 = f"SELECT * FROM {TABLE_NAME}"
    query_2 = f"SELECT AVG(MC_GBP_Billion) FROM {TABLE_NAME}"
    query_3 = f"SELECT Name FROM {TABLE_NAME} LIMIT 5"

    run_query(query_1, sql_connection)
    run_query(query_2, sql_connection)
    run_query(query_3, sql_connection)

    log_progress("Process Complete")

    # 6. Close Database Connection
    sql_connection.close()
    log_progress("Server Connection closed")

if __name__ == "__main__":
    main()