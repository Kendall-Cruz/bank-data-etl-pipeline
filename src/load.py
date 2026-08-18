from src.utils import log_progress

def load_to_csv(df, output_path):
    ''' Saves the DataFrame into a CSV file '''
    df.to_csv(output_path, index=False)
    log_progress("Data saved to CSV file")

def load_to_db(df, sql_connection, table_name):
    ''' Loads the DataFrame into a database table '''
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)
    log_progress("Data loaded to Database as a table, Executing queries")