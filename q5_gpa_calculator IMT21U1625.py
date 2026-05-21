# Student Grade System (GPA Calculator)
# Calculates GPA based on course scores and credit units

def get_grade_and_points(score):
    """Convert a score to a grade letter and grade point."""
    if 70 <= score <= 100:
        return "A", 5
    elif 60 <= score <= 69:
        return "B", 4
    elif 50 <= score <= 59:
        return "C", 3
    elif 45 <= score <= 49:
        return "D", 2
    elif 40 <= score <= 44:
        return "E", 1
    elif 0 <= score <= 39:
        return "F", 0
    else:
        return None, None  # Invalid score

def calculate_gpa(courses):
    """Calculate GPA using the formula: sum(grade_point * credit_unit) / sum(credit_unit)."""
    total_weighted_points = sum(c["grade_point"] * c["credit_unit"] for c in courses)
    total_credit_units = sum(c["credit_unit"] for c in courses)

    if total_credit_units == 0:
        return 0.0

    gpa = total_weighted_points / total_credit_units
    return round(gpa, 2)

def run_gpa_calculator():
    """Main program to collect course data and display GPA."""
    print("=" * 40)
    print("   Student Grade System (GPA Calculator)")
    print("=" * 40)

    courses = []  # List to store course dictionaries

    while True:
        print("\nEnter course details (or type 'done' to finish):")
        course_name = input("Course name: ").strip()

        if course_name.lower() == "done":
            if len(courses) == 0:
                print("No courses entered. Please add at least one course.")
                continue
            break

        # Get and validate score
        try:
            score = float(input("Score: "))
            if not (0 <= score <= 100):
                print("Score must be between 0 and 100.")
                continue
        except ValueError:
            print("Invalid score. Please enter a number.")
            continue

        # Get and validate credit unit
        try:
            credit_unit = int(input("Credit Unit: "))
            if credit_unit <= 0:
                print("Credit unit must be a positive number.")
                continue
        except ValueError:
            print("Invalid credit unit. Please enter a whole number.")
            continue

        # Determine grade and grade point
        grade, grade_point = get_grade_and_points(score)

        if grade is None:
            print("Invalid score range. Please enter a score between 0 and 100.")
            continue

        # Store course data as a dictionary
        course = {
            "name": course_name,
            "score": score,
            "credit_unit": credit_unit,
            "grade": grade,
            "grade_point": grade_point
        }
        courses.append(course)

        print(f"Grade: {grade} (Grade Point: {grade_point})")

    # Display summary table
    print("\n" + "=" * 55)
    print(f"{'Course':<12} {'Score':<8} {'Credit Unit':<14} {'Grade':<8} {'Points'}")
    print("-" * 55)

    for c in courses:
        print(f"{c['name']:<12} {c['score']:<8} {c['credit_unit']:<14} {c['grade']:<8} {c['grade_point']}")

    print("=" * 55)

    # Calculate and display GPA
    gpa = calculate_gpa(courses)
    total_units = sum(c["credit_unit"] for c in courses)
    total_weighted = sum(c["grade_point"] * c["credit_unit"] for c in courses)

    print(f"Total Credit Units  : {total_units}")
    print(f"Total Grade Points  : {total_weighted}")
    print(f"\nFinal GPA = {gpa}")
    print("=" * 55)

# Run the GPA calculator
run_gpa_calculator()
