import csv

def calculate_relative_grades(student_records: list[dict]) -> list[dict]:
    """
    Assigns grades based on the highest final score
    """
    if not student_records:
        return student_records

    best = max(student["final"] for student in student_records)

    for student in student_records:
        score = student["final"]

        if score >= best - 10:
            grade = "A"
        elif score >= best - 20:
            grade = "B"
        elif score >= best - 30:
            grade = "C"
        elif score >= best - 40:
            grade = "D"
        else:
            grade = "F"

        student["grade"] = grade

    return student_records


def write_to_csv(student_records: list[dict]) -> None:
    """
    Saves all student data into the csv file.
    """
    with open("grades.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Name", "Score 1", "Score 2", "Score 3", "Score 4", "Final", "Grade"])

        for student in student_records:
            scores = student["scores"] + ["N/A"] * (4 - len(student["scores"]))  # add this to make it look better for the CSV

            writer.writerow([
                student["name"],
                scores[0],
                scores[1],
                scores[2],
                scores[3],
                student["final"],
                student["grade"]
            ])


def format_results(student_records: list[dict]) -> str:
    """
    This returns the results as one string for the box
    """
    output = ""

    for student in student_records:
        output += f"{student['name']} - Final: {student['final']}, Grade: {student['grade']}\n"

    return output