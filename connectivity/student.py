import mysql.connector

# Database Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kavin2526",
    database="studentA"
)

cursor = conn.cursor()

# Create Student
def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    query = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"
    values = (name, age, course)

    cursor.execute(query, values)
    conn.commit()

    print("Student Added Successfully!")

# Read Students
def view_students():
    query = "SELECT * FROM students"
    cursor.execute(query)

    students = cursor.fetchall()

    print("\nStudent Records")
    print("-" * 40)

    for student in students:
        print(f"ID: {student[0]}")
        print(f"Name: {student[1]}")
        print(f"Age: {student[2]}")
        print(f"Course: {student[3]}")
        print("-" * 40)

# Update Student
def update_student():
    student_id = int(input("Enter Student ID: "))

    name = input("Enter New Name: ")
    age = int(input("Enter New Age: "))
    course = input("Enter New Course: ")

    query = """
    UPDATE students
    SET name=%s, age=%s, course=%s
    WHERE id=%s
    """

    values = (name, age, course, student_id)

    cursor.execute(query, values)
    conn.commit()

    print("Student Updated Successfully!")

# Delete Student
def delete_student():
    student_id = int(input("Enter Student ID to Delete: "))

    query = "DELETE FROM students WHERE id=%s"

    cursor.execute(query, (student_id,))
    conn.commit()

    print("Student Deleted Successfully!")

# Main Menu
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")

# Close Connection
cursor.close()
conn.close()
