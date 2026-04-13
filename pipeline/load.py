import psycopg2
from dotenv import load_dotenv
import os
import json
from psycopg2.extras import execute_batch

load_dotenv()

def load_raw_data(data):
    conn = psycopg2.connect(
        dbname = os.getenv("dbname"),
        user = os.getenv("user"),
        password = os.getenv("password"),
        host = os.getenv("host"),
        port = os.getenv("port")
    )

    cursor = conn.cursor()
    
    raw_query = """
                INSERT INTO raw_users (id,raw_data)
                VALUE (%s, %s)
                ON CONFLICT (id) DO NOTHING;          
                """
    
    raw_records = [(user["id"],json.dumps(user)) for user in data]

    execute_batch(cursor,raw_query,raw_records)

def load_data(data):
    conn = psycopg2.connect(
        dbname = os.getenv("dbname"),
        user = os.getenv("user"),
        password = os.getenv("password"),
        host = os.getenv("host"),
        port = os.getenv("port")
    )

    cursor = conn.cursor()

    #loading cleaned data
    cleaned_query = """
            INSERT INTO users (id, name, email, city)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (id) DO NOTHING;
            """
    cleaned_records = [(user["id"], user["name"], user["email"], user["city"]) for user in data]

    execute_batch(cursor,cleaned_query,cleaned_records)

    conn.commit()
    cursor.close()
    conn.close()

def get_last_loaded_id():
    conn = psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )
    cursor = conn.cursor()
    
    cursor.execute("SELECT MAX(id) FROM users_cleaned;")
    result = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return result if result else 0