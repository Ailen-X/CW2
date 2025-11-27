import pandas as pd
from app.data.db import connect_database


def get_all_tickets():
    """Get all IT tickets."""
    conn = connect_database()
    df = pd.read_sql_query("SELECT * FROM it_tickets", conn)
    conn.close()
    return df


def get_tickets_by_status(status):
    """Get tickets by status."""
    conn = connect_database()
    query = "SELECT * FROM it_tickets WHERE status = ?"
    df = pd.read_sql_query(query, conn, params=(status,))
    conn.close()
    return df


def insert_ticket(priority, description, status, assigned_to, created_at, resolution_time_hours):
    """Insert new IT ticket."""
    conn = connect_database()
    cursor = conn.cursor()

    insert_sql = """
    INSERT INTO it_tickets
    (priority, description, status, assigned_to, created_at, resolution_time_hours)
    VALUES (?, ?, ?, ?, ?, ?)
    """

    cursor.execute(insert_sql, (priority, description, status, assigned_to, created_at, resolution_time_hours))
    conn.commit()
    ticket_id = cursor.lastrowid
    conn.close()

    return ticket_id


def update_ticket_status(ticket_id, new_status):
    """Update ticket status."""
    conn = connect_database()
    cursor = conn.cursor()

    update_sql = "UPDATE it_tickets SET status = ? WHERE ticket_id = ?"
    cursor.execute(update_sql, (new_status, ticket_id))
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()

    return rows_affected


def delete_ticket(ticket_id):
    """Delete a ticket."""
    conn = connect_database()
    cursor = conn.cursor()

    delete_sql = "DELETE FROM it_tickets WHERE ticket_id = ?"
    cursor.execute(delete_sql, (ticket_id,))
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()

    return rows_affected