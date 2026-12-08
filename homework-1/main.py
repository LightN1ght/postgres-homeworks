"""Скрипт для заполнения данными таблиц в БД Postgres."""

import csv
from getpass import getpass
from pathlib import Path

import psycopg2


def load_csv(cursor, csv_path, query):
    with csv_path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute(query, row)


def main():
    data_dir = Path(__file__).parent / "north_data"
    connection = psycopg2.connect(
        host="127.0.0.1",
        port=5432,
        dbname="north",
        user="postgres",
        password=getpass("Пароль PostgreSQL: "),
    )

    try:
        with connection, connection.cursor() as cursor:
            load_csv(
                cursor,
                data_dir / "customers_data.csv",
                """
                INSERT INTO customers (customer_id, company_name, contact_name)
                VALUES (%(customer_id)s, %(company_name)s, %(contact_name)s)
                ON CONFLICT (customer_id) DO NOTHING
                """,
            )
            load_csv(
                cursor,
                data_dir / "employees_data.csv",
                """
                INSERT INTO employees (
                    employee_id, first_name, last_name, title, birth_date, notes
                )
                VALUES (
                    %(employee_id)s, %(first_name)s, %(last_name)s,
                    %(title)s, %(birth_date)s, %(notes)s
                )
                ON CONFLICT (employee_id) DO NOTHING
                """,
            )
            load_csv(
                cursor,
                data_dir / "orders_data.csv",
                """
                INSERT INTO orders (order_id, customer_id, employee_id, order_date, ship_city)
                VALUES (%(order_id)s, %(customer_id)s, %(employee_id)s, %(order_date)s, %(ship_city)s)
                ON CONFLICT (order_id) DO NOTHING
                """,
            )
    finally:
        connection.close()

    print("Данные из CSV загружены в базу north")


if __name__ == "__main__":
    main()
