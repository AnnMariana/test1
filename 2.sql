--SELECT * FROM employees
--SELECT last_name,salary FROM employees
--SELECT last_name,salary FROM employees WHERE salary>60000
--замовлення користувача який в usa
--SELECT * FROM orders 
--WHERE customer_id=(
 --SELECT customer_id FROM customers WHERE country = 'USA'
--);


SELECT * FROM orders 
WHERE customer_id IN(
 SELECT customer_id FROM customers WHERE country = 'USA'
);