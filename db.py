import sqlite3


conn = sqlite3.connect("university.db")

cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute('''CREATE TABLE IF NOT EXISTS student(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    major TEXT)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS courses(
                course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_name TEXT,
                instructor TEXT)''')
cursor.execute('''CREATE TABLE IF NOT EXISTS student_courses (
                    student_id INTEGER,
                    course_id INTEGER,
                    FOREIGN KEY (student_id) REFERENCES students(id),
                    FOREIGN KEY (course_id) REFERENCES courses(course_id),
                    PRIMARY KEY (student_id, course_id)
                )''')
while True:
    print("\n1. Додати нового студента")
    print("2. Додати новий курс")
    print("3. Показати список студентів")
    print("4. Показати список курсів")
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    # Отримання вибору користувача
    choice = input("Оберіть опцію (1-7): ")
    if choice == "1":
        name = input("Введіть ім'я студента: ")
        age = int(input("Введіть вік студента: "))
        major = input("Введіть спеціальність студента: ")

        # Додавання нового студента
        cursor.execute("INSERT INTO students (name, age, major) VALUES (?, ?, ?)", (name, age, major))
        conn.commit()
    elif choice == "2":
        course_name = input("Введіть назву курсу: ")
        instructor = input("Введіть викладача курсу: ")

        # Додавання нового курсу
        cursor.execute("INSERT INTO courses (course_name, instructor) VALUES (?, ?)", (course_name, instructor))
        conn.commit()