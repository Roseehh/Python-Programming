import sqlite3

try:
    # Connect to the database
    connection = sqlite3.connect('roshini_db.db')
    cursor = connection.cursor()
    cursor .execute("SELECT * FROM student")
    print("Students in the database:")
    for row in cursor.fetchall():
        print(row)
except sqlite3.Error as e:
    print(f"Sqlite error: {e}")
finally:
    if connection:
        connection.close()