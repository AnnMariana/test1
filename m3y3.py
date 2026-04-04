import sqlite3
from datetime import datetime

# Підключення до БД
conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

# Створення таблиць
cursor.execute('''CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL
)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    order_date DATE NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)''')

# ===== CLI =====
while True:
    print("\n=== Онлайн-магазин ===")
    print("1. Додати товар")
    print("2. Додати клієнта")
    print("3. Створити замовлення")
    print("4. Показати всі товари")
    print("5. Показати всіх клієнтів")
    print("6. Загальний обсяг продажів")
    print("7. Кількість замовлень по клієнтах")
    print("8. Середній чек")
    print("9. Найпопулярніша категорія")
    print("10. Кількість товарів по категоріях")
    print("11. Підвищити ціни смартфонів на 10%")
    print("12. Вийти")

    choice = input("Оберіть опцію: ")

    # 1. Додати товар
    if choice == "1":
        name = input("Назва товару: ")
        category = input("Категорія: ")
        price = float(input("Ціна: "))

        cursor.execute(
            "INSERT INTO products (name, category, price) VALUES (?, ?, ?)",
            (name, category, price)
        )
        conn.commit()

    # 2. Додати клієнта
    elif choice == "2":
        first_name = input("Ім'я: ")
        last_name = input("Прізвище: ")
        email = input("Email: ")

        try:
            cursor.execute(
                "INSERT INTO customers (first_name, last_name, email) VALUES (?, ?, ?)",
                (first_name, last_name, email)
            )
            conn.commit()
        except:
            print("Помилка: email вже існує!")

    # 3. Замовлення
    elif choice == "3":
        customer_id = int(input("ID клієнта: "))
        product_id = int(input("ID товару: "))
        quantity = int(input("Кількість: "))
        date = datetime.now().date()

        cursor.execute(
            "INSERT INTO orders (customer_id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)",
            (customer_id, product_id, quantity, date)
        )
        conn.commit()

    # 4. Показати товари
    elif choice == "4":
        cursor.execute("SELECT * FROM products")
        for row in cursor.fetchall():
            print(row)

    # 5. Показати клієнтів
    elif choice == "5":
        cursor.execute("SELECT * FROM customers")
        for row in cursor.fetchall():
            print(row)

    # 6. Загальний обсяг продажів
    elif choice == "6":
        cursor.execute('''
            SELECT SUM(products.price * orders.quantity)
            FROM orders
            JOIN products ON orders.product_id = products.product_id
        ''')
        total = cursor.fetchone()[0]
        print("Загальний обсяг продажів:", total if total else 0)

    # 7. Кількість замовлень на клієнта
    elif choice == "7":
        cursor.execute('''
            SELECT customers.first_name, customers.last_name, COUNT(orders.order_id)
            FROM customers
            INNER JOIN orders ON customers.customer_id = orders.customer_id
            GROUP BY customers.customer_id
        ''')

        for row in cursor.fetchall(): #забирає всі результати sql запиту
            print(f"{row[0]} {row[1]} - {row[2]} замовлень") #Повертає список кортежів (типу список рядків з таблиці)

    # 8. Середній чек
    elif choice == "8":
        cursor.execute('''
            SELECT AVG(total) FROM (
                SELECT SUM(products.price * orders.quantity) as total
                FROM orders
                JOIN products ON orders.product_id = products.product_id
                GROUP BY orders.order_id
            )
        ''')
        avg = cursor.fetchone()[0]   #Забирає ОДИН рядок результату Використовується коли результат тільки один (наприклад AVG, SUM)
        print("Середній чек:", avg if avg else 0) #Це скорочений запис: якщо avg є → показати його якщо None → показати 0

    # 9. Найпопулярніша категорія
    elif choice == "9":
        cursor.execute('''
            SELECT products.category, COUNT(*) as count
            FROM orders
            JOIN products ON orders.product_id = products.product_id
            GROUP BY products.category
            ORDER BY count DESC
            LIMIT 1
        ''')
        result = cursor.fetchone()
        print("Найпопулярніша категорія:", result)

    # 10. Кількість товарів по категоріях
    elif choice == "10":
        cursor.execute('''
            SELECT category, COUNT(*)
            FROM products
            GROUP BY category
        ''')
        for row in cursor.fetchall():
            print(row)

    # 11. Оновлення цін
    elif choice == "11":
        cursor.execute('''
            UPDATE products
            SET price = price * 1.10
            WHERE category = 'смартфони'
        ''')
        conn.commit()
        print("Ціни оновлено!")

    # 12. Вихід
    elif choice == "12":
        save = input("Зберегти зміни? (так/ні): ").lower()
        if save != "так":
            conn.rollback()
            print("Зміни скасовано.")
        else:
            conn.commit()
            print("Зміни збережено.")
        break

    else:
        print("Невірний вибір!")

# Закриття
conn.close()