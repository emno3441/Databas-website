from decimal import Decimal, InvalidOperation

from db_connection import mysql_connection


def prompt_discount() -> Decimal | None:
    while True:
        value = input("New discount (0 to 1, blank to keep current): ").strip()
        if not value:
            return None

        try:
            discount = Decimal(value)
        except InvalidOperation:
            print("Enter a numeric discount between 0 and 1.")
            continue

        if not discount.is_finite() or not Decimal("0") <= discount <= Decimal("1"):
            print("Enter a numeric discount between 0 and 1.")
            continue

        return discount


def main() -> None:
    try:
        product_id = int(input("Product ID: "))
    except ValueError:
        print("Product ID must be an integer.")
        return

    with mysql_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT discount FROM PRODUCT WHERE product_id = %s",
                (product_id,),
            )
            row = cursor.fetchone()
            if row is None:
                print(f"No product found with ID {product_id}.")
                return

            print(f"Current discount: {row[0]}")
            new_discount = prompt_discount()
            if new_discount is None:
                print("Discount unchanged.")
                return

            cursor.execute(
                "UPDATE PRODUCT SET discount = %s WHERE product_id = %s",
                (new_discount, product_id),
            )
            connection.commit()
            print(f"Discount updated to {new_discount}.")


if __name__ == "__main__":
    main()
