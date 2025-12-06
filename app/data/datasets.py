
import pandas as pd
from app.data.db import connect_database


def load_datasets_from_csv(csv_path):
    df = pd.read_csv(csv_path)
    conn = connect_database()
    df.to_sql("datasets_metadata", conn, if_exists="append", index=False)
    conn.close()
    return len(df)


def get_all_datasets():
    conn = connect_database()
    df = pd.read_sql_query("SELECT * FROM datasets_metadata", conn)
    conn.close()
    return df


def insert_dataset(dataset_name, category, source, last_updated, record_count, file_size_mb):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO datasets_metadata 
        (dataset_name, category, source, last_updated, record_count, file_size_mb)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (dataset_name, category, source, last_updated, record_count, file_size_mb))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def delete_dataset(dataset_id):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM datasets_metadata WHERE id = ?", (dataset_id,))
    conn.commit()
    count = cursor.rowcount
    conn.close()
    return count
