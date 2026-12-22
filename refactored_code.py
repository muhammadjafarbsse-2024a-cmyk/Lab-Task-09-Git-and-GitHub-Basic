# Task 04 - Refactored Student Result Code

PASS_MARK = 50
TOTAL_MARKS = 300


def get_status(mark):
    """Return Pass if a subject mark meets the passing mark; otherwise Fail."""
    if mark >= PASS_MARK:
        return "Pass"
    return "Fail"


def display_student_result(student_name, subject1, subject2, subject3):
    """Display subject statuses, total marks, and percentage."""
    subject_marks = [subject1, subject2, subject3]
    total_marks = sum(subject_marks)
    percentage = total_marks / TOTAL_MARKS * 100

    print("Name:", student_name)
    for subject_number, mark in enumerate(subject_marks, start=1):
        print(f"Subject {subject_number}: {get_status(mark)}")

    print("Total:", total_marks)
    print("Percentage:", percentage)


if __name__ == "__main__":
    display_student_result("Ali", 80, 70, 90)
