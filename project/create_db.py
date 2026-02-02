import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

try:
    # Connect to default 'postgres' database
    con = psycopg2.connect(
        dbname='postgres',
        user='postgres',
        host='localhost',
        password='jithin'
    )
    con.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cursor = con.cursor()
    
    # Check if database exists
    cursor.execute("SELECT 1 FROM pg_catalog.pg_database WHERE datname = 'student_db'")
    exists = cursor.fetchone()
    
    if not exists:
        cursor.execute('CREATE DATABASE student_db')
        print("Database 'student_db' created successfully.")
    else:
        print("Database 'student_db' already exists.")
        
    cursor.close()
    con.close()

except Exception as e:
    print(f"Error: {e}")
