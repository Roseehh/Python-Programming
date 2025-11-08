import sqlite3

try:
    connection = sqlite3.connect("Roshini_db.db")
    cursor = connection.cursor()
    delect_query = "DELECT FROM student WHERE rollno = ?"
    delect_value = (1,)
    cursor.execute(delect_query, delect_value)
    connection.commit()
    print("Student record successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()