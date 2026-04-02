CREATE TABLE IF NOT EXISTS employees(
 employee_id INT PRIMARY KEY,
 first_name VARCHAR(255),
 last_name VARCHAR(255),
 salary DECIMAL(10,2) 
);

INSERT INTO employees(employee_id, first_name, last_name, salary)
VALUES 
 (101, 'John', 'Doe', 60000),
 (102, 'Jane', 'Smith', 55000),
 (103, 'Michael', 'Brown', 72000),
 (104, 'Emily', 'Davis', 48000),
 (105, 'Daniel', 'Wilson', 65000),
 (106, 'Sophia', 'Taylor', 70000);


CREATE TABLE IF NOT EXISTS customers(
 customer_id INT PRIMARY KEY, 
 customer_name VARCHAR(255),
 country VARCHAR(255)
);

INSERT INTO customers(customer_id, customer_name, country)
VALUES 
 (201, 'Acme Corp', 'USA'),
 (202, 'Global Ltd', 'UK'),
 (203, 'International LLC', 'Canada');


CREATE TABLE IF NOT EXISTS products(
 product_id INT PRIMARY KEY,
 product_name VARCHAR(255),
 price DECIMAL(10,2)
);

INSERT INTO products(product_id, product_name, price)
VALUES
 (1, 'Laptop', 1200.00),
 (2, 'Smartphone', 800.00),
 (3, 'Tablet', 500.00);


CREATE TABLE IF NOT EXISTS orders(
 order_id INT PRIMARY KEY,
 customer_id INT,
 product_id INT,
 order_date DATE,
 FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
 FOREIGN KEY (product_id) REFERENCES products(product_id)
);

INSERT INTO orders(order_id, customer_id, product_id, order_date)
VALUES
 (301, 201, 1, '2026-01-15'),
 (302, 202, 2, '2026-02-20'),
 (303, 203, 3, '2026-03-25');
 
 
INSERT INTO customers(customer_id, customer_name, country)
VALUES 
 (204, 'New Company', 'USA');
 
INSERT INTO orders(order_id, customer_id, product_id, order_date)
VALUES
 (304, 204, 1, '2026-01-31');