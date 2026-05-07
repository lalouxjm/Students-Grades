# reports.py
# Developer C — Reporting & summaries
# Branch: feature/reports

from grades import get_average



"===MY TEST==="
if __name__ == "reports":
    print("===MY TEST==")
    students = {
    "S001": {"name": "Alice", "id": "S001"},
    "S002": {"name": "Bob", "id": "S002"}}

    print(students)

    result = []

    for student in students.values():
        result.append((student["id"], student["name"]
                           ,get_average(student["grades"], student["id"])
                       ))

    print(result)
    print("===END===")
"===MY TEST==="




def get_top_students(students: dict, grades: dict, n: int = 3) -> list:

    result = []

    for student in students.values():
        result.append(
            (student["id"],student["name"],get_average(grades, student["id"])))

    result.sort(key=lambda student: student[2], reverse=True)

    return result[:n]

    """
    Return the top n students with the highest average scores.

    - Returns a list of (student_id, name, average) tuples.
    - Sorted by average in descending order (highest first).
    - If n is greater than the number of students, return all of them.
    - Students with no grades have an average of 0.0.

    Args:
        students (dict): the students database
        grades (dict): the grades database
        n (int): number of top students to return (default 3)

    Returns:
        list[tuple]: list of (student_id, name, average) sorted descending

    Example:
        >>> students = {
        ...   "S001": {"name": "Alice", "id": "S001"},
        ...   "S002": {"name": "Bob",   "id": "S002"},
        ... }
        >>> grades = {"S001": {"Math": 90}, "S002": {"Math": 70}}
        >>> get_top_students(students, grades, n=1)
        [("S001", "Alice", 90.0)]
    """
    # TODO: implement this function
    raise NotImplementedError("get_top_students is not implemented yet.")


def summarize_class(students: dict, grades: dict) -> tuple:

    def total_count(students: dict) -> int:
        student_count = 0
        for i in students:
            student_count += 1
        return student_count

    def get_class_average(grades: dict) -> float:
        total = 0
        student_count = 0

        for student_grades in grades.values():
            average = sum(student_grades.values()) / len(student_grades)

            total += average
            student_count += 1

        return total / student_count

    def get_student_average(student_grades: dict) -> float:
        return sum(student_grades.values()) / len(student_grades)

    def get_highest_average(students: dict, grades: dict):

        highest_student = None
        highest_average = -1

        for student_id, student_grades in grades.items():

            average = get_student_average(student_grades)

            if average > highest_average:
                highest_average = average
                highest_student = (
                    student_id,
                    students[student_id]["name"],
                    average
                )

        return highest_student

    def get_lowest_average(students: dict, grades: dict):

        lowest_student = None
        lowest_average = float("inf")

        for student_id, student_grades in grades.items():

            average = get_student_average(student_grades)

            if average < lowest_average:
                lowest_average = average
                lowest_student = (
                    student_id,
                    students[student_id]["name"],
                    average
                )

        return lowest_student

    return (total_count(students), get_class_average(grades), get_highest_average(grades, grades), get_lowest_average(grades, grades))

    """
    Return a summary of the whole class as a single tuple.

    The tuple must contain exactly 4 values in this order:
        (total_students, class_average, highest_average, lowest_average)

    - total_students (int): number of students in the database
    - class_average (float): average of all students' averages, rounded to 2 decimals
    - highest_average (float): the best individual average in the class
    - lowest_average (float): the worst individual average in the class

    - If there are no students, return (0, 0.0, 0.0, 0.0).

    Args:
        students (dict): the students database
        grades (dict): the grades database

    Returns:
        tuple: (total_students, class_average, highest_average, lowest_average)

    Example:
        students = {
        ...   "S001": {"name": "Alice", "id": "S001"},
        ...   "S002": {"name": "Bob",   "id": "S002"},
        ... }
        grades = {"S001": {"Math": 80}, "S002": {"Math": 60}}
        summarize_class(students, grades)
        (2, 70.0, 80.0, 60.0)
    """
    # TODO: implement this function
    raise NotImplementedError("summarize_class is not implemented yet.")


def export_report(students: dict, grades: dict) -> str:
    """
    Generate and return a formatted text report as a single string.

    The report must follow this exact format:
    ─────────────────────────────────
    GRADEBOOK REPORT
    Total students: 3
    Class average:  75.33

    STUDENT DETAILS
    S001 | Alice Smith     | Avg:  85.00 | Subjects: English, Math, Science
    S002 | Bob Martin      | Avg:  62.50 | Subjects: Math, Science
    S003 | Carol White     | Avg:   0.00 | Subjects: none
    ─────────────────────────────────

    Rules:
    - Student names are left-aligned in a field of 16 characters.
    - Averages are right-aligned with 2 decimal places.
    - Subjects are listed in alphabetical order, comma-separated.
    - If a student has no grades, show "none" for subjects.
    - Use summarize_class() to get total_students and class_average.
    - Students are listed in alphabetical order by name.

    Args:
        students (dict): the students database
        grades (dict): the grades database

    Returns:
        str: the complete formatted report
    """
    # TODO: implement this function
    raise NotImplementedError("export_report is not implemented yet.")
