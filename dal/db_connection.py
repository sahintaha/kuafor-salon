import mysql.connector
from config import DB_CONFIG


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def callproc_select(proc_name, args=()):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.callproc(proc_name, args)
        for rs in cursor.stored_results():
            return rs.fetchall()
        return []
    finally:
        cursor.close()
        conn.close()


def callproc_select_one(proc_name, args=()):
    rows = callproc_select(proc_name, args)
    return rows[0] if rows else None


def callproc_write(proc_name, args=()):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.callproc(proc_name, args)
        conn.commit()
        for rs in cursor.stored_results():
            return rs.fetchone()
        return None
    finally:
        cursor.close()
        conn.close()
