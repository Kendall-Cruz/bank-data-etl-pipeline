import pandas as pd
from datetime import datetime
from src.config import LOG_FILE

def log_progress(message):
    ''' Logs the progress message with a numeric month timestamp into LOG_FILE '''
    timestamp_format = '%Y-%m-%d-%H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open(LOG_FILE, 'a') as file:
        file.write(f"{timestamp} : {message}\n")

def run_query(query_statement, sql_connection):
    ''' Executes a query on the database, prints results, and logs execution '''
    print(f"\nQuery statement: {query_statement}")
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)
    log_progress(f"Executed Query: {query_statement}")