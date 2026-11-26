
# GradeLens - Student Grade Analyzer

# Subjects included in the analysis
SUBJECTS = ["Mathematics", "Physics", "Chemistry", "English", "Computer Science"]


def get_valid_marks(subject):
    """Accept marks only within the range 0-100."""
    while True:
        try:
            marks = float(input(f"Enter marks in {subject} (0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_grade(average):
    """Determine grade based on average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 40:
        return "E"
    else:
        return "F"


def analyze_student(name, marks):
    """Calculate academic performance for one student."""
    total = sum(marks.values())
    average = total / len(marks)

    failed_subjects = [
        subject for subject, score in marks.items()
        if score < 40
    ]

    status = "PASS" if not failed_subjects else "FAIL"

    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": calculate_grade(average),
        "status": status,
        "failed_subjects": failed_subjects
    }


def profile_student(student):
    """Identify individual academic strengths and weaknesses."""

    marks = student["marks"]

    strongest = max(marks, key=marks.get)
    weakest = min(marks, key=marks.get)

    low_scoring = [
        subject for subject, score in marks.items()
        if score < 50
    ]

    print("\nACADEMIC PERFORMANCE PROFILE")
    print("-" * 45)
    print(f"Strongest Subject : {strongest} ({marks[strongest]})")
    print(f"Weakest Subject   : {weakest} ({marks[weakest]})")

    if low_scoring:
        print("Subjects needing improvement:",
              ", ".join(low_scoring))
    else:
        print("No subject below 50 marks.")

    if student["average"] >= 70 and student["failed_subjects"]:
        print("Insight: Overall average hides a failing subject.")

    elif student["average"] >= 70 and low_scoring:
        print("Insight: Good overall performance, but some subjects need attention.")

    elif student["average"] < 40:
        print("Insight: Overall academic support may be needed.")

    else:
        print("Insight: Performance is relatively consistent.")

    print("-" * 45)


def display_report(student):
    """Display an individual student's performance report."""
    print("\n" + "=" * 45)
    print(f"STUDENT REPORT: {student['name']}")
    print("=" * 45)

    for subject, marks in student["marks"].items():
        print(f"{subject:<22}: {marks:>6.1f}")

    print("-" * 45)
    print(f"Total Marks            : {student['total']:.1f}/500")
    print(f"Average                : {student['average']:.2f}%")
    print(f"Grade                  : {student['grade']}")
    print(f"Result                 : {student['status']}")

    if student["failed_subjects"]:
        print("Subjects requiring attention:",
              ", ".join(student["failed_subjects"]))

    print("=" * 45)


def main():
    print("\nWELCOME TO GRADELENS")
    print("Student Grade Analysis System")

    students = []

    while True:
        try:
            count = int(input("\nEnter number of students: "))

            if count > 0:
                break

            print("Enter at least one student.")

        except ValueError:
            print("Please enter a valid whole number.")

    for i in range(count):
        print(f"\n--- Student {i + 1} ---")

        name = input("Enter student name: ").strip()

        while not name:
            print("Name cannot be empty.")
            name = input("Enter student name: ").strip()

        marks = {}

        for subject in SUBJECTS:
            marks[subject] = get_valid_marks(subject)

        student = analyze_student(name, marks)
        students.append(student)

    print("\n\nINDIVIDUAL PERFORMANCE REPORTS")

    for student in students:
        display_report(student)
        profile_student(student)
     
    print("\nCLASS SUBJECT ANALYSIS")
    print("-" * 45)

    for subject in SUBJECTS:
        subject_average = sum(
            student["marks"][subject] for student in students
        ) / len(students)

        print(f"{subject:<22}: {subject_average:.2f}")

    lowest_subject = min(
        SUBJECTS,
        key=lambda subject: sum(
            student["marks"][subject] for student in students
        ) / len(students)
    )

    print(f"\nClass-wide improvement area: {lowest_subject}")
    print("-" * 45)

    print("\nCLASS SUMMARY")
    print("-" * 45)

    class_average = sum(
        student["average"] for student in students
    ) / len(students)

    passed = sum(
        student["status"] == "PASS" for student in students
    )

    failed = len(students) - passed

    topper = max(students, key=lambda student: student["average"])

    print(f"Total Students : {len(students)}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print(f"Class Average  : {class_average:.2f}%")
    print(f"Top Performer  : {topper['name']}")
    print(f"Topper Average : {topper['average']:.2f}%")

    print("-" * 45)
    print("Thank you for using GradeLens!")


if __name__ == "__main__":
    main()
