import sqlite3

DB_PATH = "yield.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS yield_data (
            lot_id TEXT NOT NULL,
            machine TEXT NOT NULL,
            yield_rate REAL,
            date TEXT NOT NULL            
        )
    """)
    conn.commit()
    conn.close()


def get_all_yield_data():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT lot_id, machine, yield_rate, date FROM yield_data") #已修改成4個參數,原本沒有lotid
    rows = cur.fetchall()
    conn.close()
    return rows


def get_yield_by_machine(machine):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT lot_id, machine, yield_rate, date FROM yield_data WHERE machine = ?",   #修改data 格式
        (machine,)
    )
    rows = cur.fetchall()
    conn.close()
    return rows


def get_yield_by_date_range(start_date, end_date):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT lot_id, machine, yield_rate, date FROM yield_data WHERE date BETWEEN ? AND ?",#修改data 格式
        (start_date, end_date)
    )
    rows = cur.fetchall()
    conn.close()
    return rows


def insert_yield_record(lot_id, machine, yield_rate, date):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO yield_data (lot_id, machine, yield_rate, date) VALUES (?, ?, ?,?)", #修改data 格式
        (lot_id, machine, yield_rate, date)
    )
    conn.commit()
    conn.close()
#try_git_commit