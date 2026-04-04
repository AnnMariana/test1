import sqlite3  # бібліотека для роботи з SQLite базою даних
from datetime import datetime  # для отримання поточної дати

# =========================
# ПІДКЛЮЧЕННЯ ДО БАЗИ ДАНИХ
# =========================
conn = sqlite3.connect("shop.db")  # створюємо або відкриваємо файл бази даних
conn.row_factory = sqlite3.Row  # дозволяє звертатись до колонок по назвах
cursor = conn.cursor()  # створюємо курсор для виконання SQL-запитів

# =========================
# СТВОРЕННЯ ТАБЛИЦЬ
# =========================

# створення таблиці товарів
cursor.execute('''CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT, -- унікальний ID товару
    name TEXT NOT NULL,                           -- назва товару
    category TEXT NOT NULL,                       -- категорія товару
    price REAL NOT NULL                           -- ціна товару
)''')

# створення таблиці клієнтів
cursor.execute('''CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT, -- унікальний ID клієнта
    first_name TEXT NOT NULL,                      -- ім'я
    last_name TEXT NOT NULL,                       -- прізвище
    email TEXT NOT NULL UNIQUE                     -- email (унікальний)
)''')

# створення таблиці замовлень
cursor.execute('''CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT, -- ID замовлення
    customer_id INTEGER NOT NULL,              -- ID клієнта
    product_id INTEGER NOT NULL,               -- ID товару
    quantity INTEGER NOT NULL,                 -- кількість товару
    order_date DATE NOT NULL,                  -- дата замовлення
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id), -- зв’язок з клієнтами
    FOREIGN KEY (product_id) REFERENCES products(product_id)     -- зв’язок з товарами
)''')

# =========================
# ГОЛОВНЕ МЕНЮ ПРОГРАМИ
# =========================
while True:  # нескінченний цикл для роботи програми
    print("\n=== Онлайн-магазин ===")  # заголовок меню
    print("1. Додати товар")  # пункт меню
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

    choice = input("Оберіть опцію: ")  # отримуємо вибір користувача

    # =========================
    # 1. ДОДАТИ ТОВАР
    # =========================
    if choice == "1":
        name = input("Назва товару: ")  # вводимо назву
        category = input("Категорія: ")  # вводимо категорію
        price = float(input("Ціна: "))  # вводимо ціну і перетворюємо в число

        cursor.execute(  # виконуємо SQL-запит
            "INSERT INTO products (name, category, price) VALUES (?, ?, ?)",  # вставка даних
            (name, category, price)  # значення
        )
        conn.commit()  # зберігаємо зміни в базі

    # =========================
    # 2. ДОДАТИ КЛІЄНТА
    # =========================
    elif choice == "2":
        first_name = input("Ім'я: ")  # вводимо ім'я
        last_name = input("Прізвище: ")  # вводимо прізвище
        email = input("Email: ")  # вводимо email

        try:
            cursor.execute(
                "INSERT INTO customers (first_name, last_name, email) VALUES (?, ?, ?)",
                (first_name, last_name, email)
            )
            conn.commit()  # зберігаємо
        except:
            print("Помилка: email вже існує!")  # помилка якщо email не унікальний

    # =========================
    # 3. СТВОРИТИ ЗАМОВЛЕННЯ
    # =========================
    elif choice == "3":
        customer_id = int(input("ID клієнта: "))  # вводимо ID клієнта
        product_id = int(input("ID товару: "))  # вводимо ID товару
        quantity = int(input("Кількість: "))  # вводимо кількість

        date = datetime.now().date()  # беремо поточну дату

        cursor.execute(
            "INSERT INTO orders (customer_id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)",
            (customer_id, product_id, quantity, date)
        )
        conn.commit()  # зберігаємо

    # =========================
    # 4. ПОКАЗАТИ ТОВАРИ
    # =========================
    elif choice == "4":
        cursor.execute("SELECT * FROM products")  # отримуємо всі товари

        for row in cursor.fetchall():  # перебираємо всі записи
            print(f"ID: {row['product_id']} | {row['name']} | {row['category']} | {row['price']} грн")

    # =========================
    # 5. ПОКАЗАТИ КЛІЄНТІВ
    # =========================
    elif choice == "5":
        cursor.execute("SELECT * FROM customers")  # отримуємо клієнтів

        for row in cursor.fetchall():
            print(f"ID: {row['customer_id']} | {row['first_name']} {row['last_name']} | {row['email']}")

    # =========================
    # 6. ЗАГАЛЬНИЙ ОБСЯГ ПРОДАЖІВ
    # =========================
    elif choice == "6":
        cursor.execute('''
            SELECT SUM(products.price * orders.quantity) AS total_sales
            FROM orders
            JOIN products ON orders.product_id = products.product_id
        ''')

        row = cursor.fetchone()  # отримуємо один результат
        total = row["total_sales"]  # беремо значення

        print("Загальний обсяг продажів:", total if total else 0)  # якщо None → 0

    # =========================
    # 7. КІЛЬКІСТЬ ЗАМОВЛЕНЬ
    # =========================
    elif choice == "7":
        cursor.execute('''
            SELECT 
                customers.first_name,
                customers.last_name,
                COUNT(orders.order_id) AS order_count
            FROM customers
            INNER JOIN orders 
            ON customers.customer_id = orders.customer_id
            GROUP BY customers.customer_id
        ''')

        for row in cursor.fetchall():
            print(f"{row['first_name']} {row['last_name']} - {row['order_count']} замовлень")

    # =========================
    # 8. СЕРЕДНІЙ ЧЕК
    # =========================
    elif choice == "8":
        cursor.execute('''
            SELECT AVG(total) AS avg_check FROM (
                SELECT SUM(products.price * orders.quantity) AS total
                FROM orders
                JOIN products ON orders.product_id = products.product_id
                GROUP BY orders.order_id
            )
        ''')

        row = cursor.fetchone()  # отримуємо результат
        avg = row["avg_check"]  # беремо середнє значення

        print("Середній чек:", avg if avg else 0)

    # =========================
    # 9. НАЙПОПУЛЯРНІША КАТЕГОРІЯ
    # =========================
    elif choice == "9":
        cursor.execute('''
            SELECT products.category, COUNT(*) AS total_orders
            FROM orders
            JOIN products ON orders.product_id = products.product_id
            GROUP BY products.category
            ORDER BY total_orders DESC
            LIMIT 1
        ''')

        row = cursor.fetchone()  # беремо один запис

        if row:
            print(f"Найпопулярніша категорія: {row['category']} ({row['total_orders']} замовлень)")
        else:
            print("Немає даних")

    # =========================
    # 10. КІЛЬКІСТЬ ТОВАРІВ ПО КАТЕГОРІЯХ
    # =========================
    elif choice == "10":
        cursor.execute('''
            SELECT category, COUNT(*) AS count
            FROM products
            GROUP BY category
        ''')

        for row in cursor.fetchall():
            print(f"{row['category']} - {row['count']} товарів")

    # =========================
    # 11. ОНОВЛЕННЯ ЦІН
    # =========================
    elif choice == "11":
        cursor.execute('''
            UPDATE products
            SET price = price * 1.10
            WHERE category = 'смартфони'
        ''')
        conn.commit()  # зберігаємо зміни
        print("Ціни оновлено!")

    # =========================
    # 12. ВИХІД
    # =========================
    elif choice == "12":
        save = input("Зберегти зміни? (так/ні): ").lower()  # питаємо користувача

        if save == "так":
            conn.commit()  # зберігаємо
            print("Зміни збережено")
        else:
            conn.rollback()  # відміняємо зміни
            print("Зміни скасовано")

        break  # вихід з циклу

    else:
        print("Невірний вибір!")  # якщо неправильний ввід

# =========================
# ЗАКРИТТЯ БАЗИ ДАНИХ
# =========================
conn.close()  # закриваємо підключення