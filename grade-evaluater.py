import csv
import os

FILE_NAME = "grades.csv"


def read_grades():
    """Reads CSV and returns list of assignments."""
    if not os.path.exists(FILE_NAME):
        print("Error: grades.csv not found.")
        return []

    with open(FILE_NAME, "r", newline="") as f:
        reader = csv.DictReader(f)  # ✅ use actual CSV header
        data = list(reader)

    return data


def validate_grades(data):
    """Ensure scores are between 0 and 100."""
    for row in data:
        try:
            score = float(row["score"])
        except (TypeError, ValueError):
            print(f"Invalid score value in {row}")
            return False

        if score < 0 or score > 100:
            print(f"Invalid score in {row['assignment']}")
            return False

    return True


def validate_weights(data):
    """Check total = 100 and 60/40 split."""
    total = 0
    formative = 0
    summative = 0

    for row in data:
        weight = float(row["weight"])
        total += weight

        if row["group"] == "Formative":
            formative += weight
        elif row["group"] == "Summative":
            summative += weight

    if total != 100:
        print("Error: Total weight must equal 100.")
        return False

    if formative != 60 or summative != 40:
        print("Error: Must have 60% Formative and 40% Summative.")
        return False

    return True


def calculate_totals(data):
    """Compute weighted scores and category averages."""
    formative_score = 0
    summative_score = 0

    for row in data:
        score = float(row["score"])
        weight = float(row["weight"])

        contribution = score * (weight / 100)

        if row["group"] == "Formative":
            formative_score += contribution
        else:
            summative_score += contribution

    total = formative_score + summative_score
    return total, formative_score, summative_score


def calculate_gpa(total):
    """GPA formula."""
    return (total / 100) * 5.0


def check_pass(formative_score, summative_score):
    """Pass requires >=50% in BOTH categories."""
    return formative_score >= 30 and summative_score >= 20


def find_resubmission(data):
    """Find highest-weight failed formative assignments."""
    failed = []

    for row in data:
        if row["group"] == "Formative":
            score = float(row["score"])
            if score < 50:
                failed.append(row)

    if not failed:
        return []

    max_weight = max(float(row["weight"]) for row in failed)

    return [
        row["assignment"]
        for row in failed
        if float(row["weight"]) == max_weight
    ]


def main():
    data = read_grades()

    if not data:
        print("No data available.")
        return

    if not validate_grades(data):
        return

    if not validate_weights(data):
        return

    total, formative, summative = calculate_totals(data)
    gpa = calculate_gpa(total)

    status = "PASSED" if check_pass(formative, summative) else "FAILED"

    print("\n--- RESULTS ---")
    print(f"Total Score: {total:.2f}")
    print(f"GPA: {gpa:.2f}")
    print(f"Status: {status}")

    if status == "FAILED":
        resubmit = find_resubmission(data)
        if resubmit:
            print("Resubmit:", ", ".join(resubmit))


if __name__ == "__main__":
    main()