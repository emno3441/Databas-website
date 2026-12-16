from db_connection import mysql_connection

def main() -> None:
    with mysql_connection() as connection:
        with connection.cursor() as cursor:
            # connection is established and can interface with cursor
            # using example query for showing all tables and then printing them
            query = "SHOW TABLES"
            cursor.execute(query)
            for row in cursor:
                print(row)

if __name__ == "__main__":
    main()