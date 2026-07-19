import mysql.connector
from mysql.connector import Error
import config
connection = mysql.connector.connect(
    host=config.MYSQL_HOST,
    port=config.MYSQL_PORT,
    user=config.MYSQL_USER,
    password=config.MYSQL_PASSWORD,
    database=config.MYSQL_DB
)

def get_connection():
    """
    Create and return a MySQL database connection.
    """
    try:
        connection = mysql.connector.connect(
    host=config.MYSQL_HOST,
    port=config.MYSQL_PORT,
    user=config.MYSQL_USER,
    password=config.MYSQL_PASSWORD,
    database=config.MYSQL_DB
        )
       

        if connection.is_connected():
            print("✅ Connected to MySQL Database")
            return connection

    except Error as e:
        print("❌ Database Connection Error:", e)
        return None


def close_connection(connection):
    """
    Close database connection safely.
    """
    if connection and connection.is_connected():
        connection.close()
        print("🔒 Database Connection Closed")


# ===============================
# INSERT
# ===============================

def execute_query(query, values=None):
    """
    Execute INSERT, UPDATE, DELETE queries.
    Returns True if successful.
    """
    connection = get_connection()

    if connection is None:
        return False

    cursor = connection.cursor()

    try:
        if values:
            cursor.execute(query, values)
        else:
            cursor.execute(query)

        connection.commit()
        return True

    except Error as e:
        print("❌ Query Error:", e)
        return False

    finally:
        cursor.close()
        close_connection(connection)


# ===============================
# SELECT (Multiple Rows)
# ===============================

def fetch_all(query, values=None):
    """
    Fetch all rows from database.
    """
    connection = get_connection()

    if connection is None:
        return []

    cursor = connection.cursor(dictionary=True)

    try:
        if values:
            cursor.execute(query, values)
        else:
            cursor.execute(query)

        return cursor.fetchall()

    except Error as e:
        print("❌ Fetch Error:", e)
        return []

    finally:
        cursor.close()
        close_connection(connection)


# ===============================
# SELECT (Single Row)
# ===============================

def fetch_one(query, values=None):
    """
    Fetch a single row.
    """
    connection = get_connection()

    if connection is None:
        return None

    cursor = connection.cursor(dictionary=True)

    try:
        if values:
            cursor.execute(query, values)
        else:
            cursor.execute(query)

        return cursor.fetchone()

    except Error as e:
        print("❌ Fetch Error:", e)
        return None

    finally:
        cursor.close()
        close_connection(connection)


# ===============================
# CHECK DATABASE CONNECTION
# ===============================

def test_connection():
    """
    Test database connectivity.
    """
    connection = get_connection()

    if connection:
        print("🎉 Database is working correctly.")
        close_connection(connection)
    else:
        print("⚠️ Unable to connect to database.")


# ===============================
# RUN THIS FILE DIRECTLY
# ===============================

if __name__ == "__main__":
    test_connection()