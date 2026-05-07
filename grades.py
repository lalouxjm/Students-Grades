# grades.py
# Developer B — Grade calculations
# Branch: feature/grades
from students import add_student


def add_grade(grades: dict, student_id: str, subject: str, score: int) -> dict:
    """
    Add or update a grade for a student in a given subject.

    - Score must be between 0 and 100 (inclusive).
      If not, print a warning and do NOT add the grade:
      "Invalid score: 110. Score must be between 0 and 100."
    - If student_id does not exist in grades yet, create their entry.
    - Overwrite the score if the subject already exists for that student.

    Args:
        grades (dict): the current grades database
        student_id (str): the student's ID
        subject (str): the subject name (e.g. "Math")
        score (int): the score between 0 and 100

    Returns:
        dict: the updated grades dictionary
    """
    if score < 0 or score > 100:
        print(f"Invalid score: {score}. Score must be between 0 and 100.")
        return grades

    if student_id not in grades:
        grades[student_id] = {}

    grades[student_id][subject] = score

    return grades

def get_average(grades: dict, student_id: str) -> float:
    """
    Calculate the average score of a student across all their subjects.

    - Returns 0.0 if the student has no grades or does not exist.
    - Round the result to 2 decimal places.

    Args:
        grades (dict): the current grades database
        student_id (str): the student's ID

    Returns:
        float: the average score, rounded to 2 decimal places

    Example:
        >>> db = {"S001": {"Math": 80, "English": 90}}
        >>> get_average(db, "S001")
        85.0
        >>> get_average(db, "S999")
        0.0
    """
    student_grades = grades.get(student_id)
    if not student_grades:
        return 0.0

    total = sum(student_grades.values())
    count = len(student_grades)

    if count == 0:
        return 0.0

    average = total / count
    return round(average, 2)


    # TODO: implement this function



def get_subjects(grades: dict) -> set:
    """
    Return the set of ALL unique subjects that appear across all students.

    - Uses a set to avoid duplicates.
    - Returns an empty set if grades is empty.

    Args:
        grades (dict): the current grades database

    Returns:
        set: a set of subject name strings

    Example:
        >>> db = {
        ...   "S001": {"Math": 80, "English": 90},
        ...   "S002": {"Math": 70, "Science": 65},
        ... }
        >>> get_subjects(db)
        {"Math", "English", "Science"}
    """
    # TODO: implement this function
    subjets = set()
    for i in grades:
        for key in grades.get(i).keys():
            subjets.add(key)

    return subjets


def get_failing_students(students: dict, grades: dict, threshold: int = 50) -> list:
    """
    Return a list of (student_id, name, average) tuples for students
    whose average score is strictly below the threshold.

    - Tuples must be sorted by average score in ascending order (lowest first).
    - Students with no grades at all should be included with average 0.0.
    - Use get_average() to compute each student's average.

    Args:
        students (dict): the students database
        grades (dict): the grades database
        threshold (int): the minimum passing average (default 50)

    Returns:
        list[tuple]: list of (student_id, name, average) sorted by average

    Example:
        >>> students = {"S001": {"name": "Alice", "id": "S001"},
        ...             "S002": {"name": "Bob",   "id": "S002"}}
        >>> grades   = {"S001": {"Math": 40}, "S002": {"Math": 80}}
        >>> get_failing_students(students, grades)
        [("S001", "Alice", 40.0)]
    """
    failing = []

    for student_id, notes in students.items():
        average = get_average( grades, student_id)
        print(average)

        if average < threshold:
            failing.append((student_id, notes["name"], average))

    failing.sort(key=lambda x: x[2])

    return failing

if __name__ == "grades":
    grades = dict()
    add_grade(grades, "S001", "Math", 92)
    add_grade(grades, "S001", "English", 88)
    add_grade(grades, "S001", "Science", 95)

    add_grade(grades, "S002", "Math", 42)
    add_grade(grades, "S002", "English", 48)


    print(grades)
    print(get_average(grades, "S002"))
    print(get_subjects(grades))

    students = {"S001": {"name": "Alice", "id": "S001"},
                "S002": {"name": "Bob", "id": "S002"}}
    print(get_failing_students(students, grades))
