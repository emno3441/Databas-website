from db_connection import mysql_connection


def main() -> None:
    try:
        department_id = int(input("Department ID: "))
    except ValueError:
        print("Department ID must be an integer.")
        return

    with mysql_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT department_id FROM DEPARTMENT WHERE department_id = %s",
                (department_id,),
            )
            if cursor.fetchone() is None:
                print(f"No department found with ID {department_id}.")
                return

            cursor.execute(
                """
                SELECT department_id, department_name
                FROM DEPARTMENT
                WHERE parent_department_id = %s
                ORDER BY department_id
                """,
                (department_id,),
            )
            child_departments = cursor.fetchall()

            if child_departments:
                for child_id, child_name in child_departments:
                    print(f"Department ID: {child_id}, Title: {child_name}")
                return

            cursor.execute(
                """
                SELECT
                    product_id,
                    product_name,
                    ROUND(price * (1 - COALESCE(discount, 0)), 2)
                        AS discounted_price
                FROM PRODUCT
                WHERE department_id = %s
                ORDER BY product_id
                """,
                (department_id,),
            )
            products = cursor.fetchall()

            for product_id, product_name, discounted_price in products:
                print(
                    f"Product ID: {product_id}\nTitle: {product_name}\n"
                    f"Retail price after discount: {discounted_price:.2f}"
                )


if __name__ == "__main__":
    main()
