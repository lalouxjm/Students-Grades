# students.py
# Developer A — Student management
# Branch: feature/students

# The student database is a dictionary with this structure:
# {
#   "S001": {"name": "Alice", "id": "S001"},
#   "S002": {"name": "Bob",   "id": "S002"},
# }


def add_student(students: dict, name: str, student_id: str) -> dict:
    if student_id in students.keys():
        print(f"Student {student_id} already exists.")
    else:
        students[student_id] = {"name": name.title(), "id": student_id}

<<<<<<< feature/students
=======
    - If student_id already exists, do NOT overwrite it.
      Print a warning message instead: "Student S001 already exists."
    - Student names should be stored with stripped whitespace and title case.
      Example: "  alice smith  " → "Alice Smith"

    Args:
        students (dict): the current students database
        name (str): full name of the student
        student_id (str): unique identifier (e.g. "S001")

    Returns:
        dict: the updated students dictionary

    Example:
        >>> db = {}
        >>> add_student(db, "alice", "S001")
        >>> db
        {"S001": {"name": "Alice", "id": "S001"}}
    """
>>>>>>> develop


def remove_student(students: dict, student_id: str) -> dict:
    if student_id not in students.keys():
        print(f"Student {student_id} not found.")
    else:
        students.pop(student_id)



def find_student(students: dict, name: str) -> list:
    return [{k: v for k, v in students.items() if name.lower() in v["name"].lower()}]

