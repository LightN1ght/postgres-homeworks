-- SQL-команды для создания таблиц
CREATE TABLE customers (
	customer_id text PRIMARY KEY,
	company_name text,
	contact_name text
);

CREATE TABLE employees (
	employee_id integer PRIMARY KEY,
	first_name text,
	last_name text,
	title text,
	birth_date date,
	notes text
);

CREATE TABLE orders (
	order_id integer PRIMARY KEY,
	customer_id text REFERENCES customers(customer_id),
	employee_id integer REFERENCES employees(employee_id),
	order_date date,
	ship_city text
)
