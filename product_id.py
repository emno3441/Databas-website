from decimal import Decimal, InvalidOperation

from db_connection import mysql_connection


def main() -> None:
    try:
        product_id = int(input("Product ID: "))
    except ValueError:
        print("Product ID must be an integer.")
        return

    # connecting to database
    with mysql_connection() as connection:
        with connection.cursor() as cursor:
            # finding product
            cursor.execute(
                "SELECT discount FROM PRODUCT WHERE product_id = %s",
                (product_id,),
            )
            row = cursor.fetchone()
            # if not found, throw "error"
            if row is None:
                print(f"No product found with ID {product_id}.")
                return

            # if found, print current discount
            print(f"Current discount: {row[0]}")

            # prompt for new discount
            while True:
                value = input("New discount (0 to 1, blank to keep current): ").strip()

                # breaks and returns if user doesn't wanna change discount
                if not value:
                    print("Discount unchanged.")
                    return

                try:
                    new_discount = Decimal(value)
                except InvalidOperation:
                    print("Enter a numeric discount between 0 and 1.")
                    continue

                if (
                    not new_discount.is_finite()
                    or not Decimal("0") <= new_discount <= Decimal("1")
                ):
                    print("Enter a numeric discount between 0 and 1.")
                    continue

                break
            # breaks and prepares the database update, commits it and prints a success message
            cursor.execute(
                "UPDATE PRODUCT SET discount = %s WHERE product_id = %s",
                (new_discount, product_id),
            )
            connection.commit()
            print(f"Discount updated to {new_discount}.")


if __name__ == "__main__":
    main()
