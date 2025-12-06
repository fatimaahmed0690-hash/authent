
import pandas as pd
from app.data.db import connect_database


def load_tickets_from_csv(csv_path):
    df = pd.read_csv(csv_path)
    conn = connect_database()
    df.to_sql("it_tickets", conn, if_exists="append", index=False)
    conn.close()
    return len(df)


def get_all_tickets():
    conn = connect_database()
    df = pd.read_sql_query("SELECT * FROM it_tickets", conn)
    conn.close()
    return df


def insert_ticket(ticket_id, priority, status, category, subject, description,
                  created_date, resolved_date=None, assigned_to=None):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO it_tickets
        (ticket_id, priority, status, category, subject, description,
         created_date, resolved_date, assigned_to)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (ticket_id, priority, status, category, subject,
          description, created_date, resolved_date, assigned_to))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def update_ticket_status(ticket_id, new_status):
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE it_tickets
        SET status = ?
        WHERE ticket_id = ?
    """, (new_status, ticket_id))
    conn.commit()
    count = cursor.rowcount
    conn.close()
    return count
