def get_grade(marks):
    if marks >= 80:
        return "A+", 5.00
    elif marks >= 70:
        return "A", 4.00
    elif marks >= 60:
        return "A-", 3.50
    elif marks >= 50:
        return "B", 3.00
    elif marks >= 40:
        return "C", 2.00
    elif marks >= 33:
        return "D", 1.00
    else:
        return "F", 0.00


def read_marks(name):
    while True:
        text = input(f"Marks for {name}: ")
        try:
            marks = float(text)
        except ValueError:
            print("  ⚠️ Please enter a number.")
            continue
        if 0 <= marks <= 100:
            return marks
        print("  ⚠️ Marks must be between 0 and 100. Try again.")


count_text = input("How many students? ")
while not count_text.isdigit():
    count_text = input("Please enter a whole number (0 or more): ")
n = int(count_text)

if n == 0:
    print("No students")
else:
    total = 0
    highest = -1
    highest_name = ""
    lowest = 101
    lowest_name = ""
    passed = 0
    failed = 0
    a_plus = 0
    results = []

    for i in range(1, n + 1):
        name = input(f"\nName of student #{i}: ")
        marks = read_marks(name)
        grade, gpa = get_grade(marks)

        results.append((name, marks, grade, gpa))

        total += marks

        if marks > highest:
            highest = marks
            highest_name = name
        if marks < lowest:
            lowest = marks
            lowest_name = name

        if grade == "F":
            failed += 1
        else:
            passed += 1
        if grade == "A+":
            a_plus += 1

    print("\n" + "=" * 45)
    print(f"{'Name':<12}{'Marks':<10}{'Grade':<8}{'GPA':<6}")
    print("-" * 45)
    for name, marks, grade, gpa in results:
        print(f"{name:<12}{marks:<10g}{grade:<8}{gpa:<6.2f}")
    print("=" * 45)

    average = total / n
    print("\n📊 Summary")
    print(f"Class average   : {average:.2f}")
    print(f"Highest marks   : {highest_name} ({highest:g})")
    print(f"Lowest marks    : {lowest_name} ({lowest:g})")
    print(f"Passed          : {passed}")
    print(f"Failed          : {failed}")
    print(f"Got A+          : {a_plus}")