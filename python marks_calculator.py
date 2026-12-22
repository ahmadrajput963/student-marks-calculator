

### Python کوڈ (`marks_calculator.py`)

#python
FILE_NAME = "student_records.txt"


def calculate_grade(percentage):
    if percentage >= 80:
        return "A+"
    if percentage >= 70:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 50:
        return "C"
    return "Fail"


def add_record():
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        subjects = int(input("Number of subjects: "))
        if subjects <= 0:
            print("Enter a number greater than 0.")
            return
    except ValueError:
        print("Please enter a valid whole number.")
        return

    total_obtained = 0.0
    total_max = 0.0

    for i in range(1, subjects + 1):
        try:
            obtained = float(input(f"Subject {i} obtained marks: "))
            max_marks = float(input(f"Subject {i} total marks: "))
        except ValueError:
            print("Invalid marks entered. Skipping record.")
            return

        if max_marks <= 0 or obtained < 0 or obtained > max_marks:
            print("Marks out of range. Skipping record.")
            return

        total_obtained += obtained
        total_max += max_marks

    percentage = (total_obtained / total_max) * 100
    grade = calculate_grade(percentage)

    line = (
        f"{name} | {total_obtained:.1f}/{total_max:.1f} | "
        f"{percentage:.2f}% | Grade: {grade}\n"
    )

    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(line)

    print(f"Saved: {percentage:.2f}% ({grade})")


def view_records():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            content = f.read().strip()
    except FileNotFoundError:
        print("No saved records yet.")
        return

    if not content:
        print("No saved records yet.")
        return

    print("\n--- Saved Records ---")
    print(content)


def main():
    while True:
        print("\n1. Add student record")
        print("2. View saved records")
        print("3. Exit")
        choice = input("Choose (1-3): ").strip()

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
