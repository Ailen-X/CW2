import pandas as pd
from app.data.db import connect_database


def get_all_datasets():
    """Get all datasets metadata."""
    conn = connect_database()
    df = pd.read_sql_query("SELECT * FROM datasets_metadata", conn)
    conn.close()
    return df


def get_datasets_by_uploaded_by(uploaded_by):
    """Get datasets by uploaded_by."""
    conn = connect_database()
    query = "SELECT * FROM datasets_metadata WHERE uploaded_by = ?"
    df = pd.read_sql_query(query, conn, params=(uploaded_by,))
    conn.close()
    return df


def insert_dataset(name, rows, columns, uploaded_by, upload_date):
    """Insert new dataset metadata."""
    conn = connect_database()
    cursor = conn.cursor()

    insert_sql = """
    INSERT INTO datasets_metadata
    (name, rows, columns, uploaded_by, upload_date)
    VALUES (?, ?, ?, ?, ?)
    """

    cursor.execute(insert_sql, (name, rows, columns, uploaded_by, upload_date))
    conn.commit()
    dataset_id = cursor.lastrowid
    conn.close()

    return dataset_id


def update_dataset(dataset_id, name=None, rows=None, columns=None, uploaded_by=None, upload_date=None):
    """Update dataset metadata."""
    conn = connect_database()
    cursor = conn.cursor()

    # Build dynamic update query
    updates = []
    params = []
    if name is not None:
        updates.append("name = ?")
        params.append(name)
    if rows is not None:
        updates.append("rows = ?")
        params.append(rows)
    if columns is not None:
        updates.append("columns = ?")
        params.append(columns)
    if uploaded_by is not None:
        updates.append("uploaded_by = ?")
        params.append(uploaded_by)
    if upload_date is not None:
        updates.append("upload_date = ?")
        params.append(upload_date)

    if not updates:
        conn.close()
        return 0

    params.append(dataset_id)
    update_sql = f"UPDATE datasets_metadata SET {', '.join(updates)} WHERE dataset_id = ?"
    cursor.execute(update_sql, params)
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()

    return rows_affected


def delete_dataset(dataset_id):
    """Delete a dataset."""
    conn = connect_database()
    cursor = conn.cursor()

    delete_sql = "DELETE FROM datasets_metadata WHERE dataset_id = ?"
    cursor.execute(delete_sql, (dataset_id,))
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()

    return rows_affected