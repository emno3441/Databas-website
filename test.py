from db_connection import mysql_connection

query = "SHOW TABLES"

with mysql_connection() as connection:
    with connection.cursor() as cursor:
        cursor.execute(query)
        for row in cursor:
            print(row)
