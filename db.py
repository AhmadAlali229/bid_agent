import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]
    )

def save_to_db(name, client, deadline, value, source_email, summary):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO opportunities (name, client, deadline, value, source_email, summary)
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING id
    """, (name, client, deadline, value, source_email, summary))
    row_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"status": "saved", "id": row_id}

def query_database(sql):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    cols = [desc[0] for desc in cur.description]
    cur.close()
    conn.close()
    return [dict(zip(cols, row)) for row in rows]
