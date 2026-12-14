def calculate_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def main():
    # Pre-loaded student data
    students = {
        "Priya": 90,
        "Divya": 80,
        "Savitha": 70,
        "Vidya": 60,
    }

    # Print the main results table
    print("\n" + "=" * 45)
    print(f"{'Student Name':<20} | {'Score':<10} | {'Grade':<8}")
    print("=" * 45)

    total_score = 0
    highest_student = None
    lowest_student = None

    for name, score in students.items():
        grade = calculate_grade(score)
        print(f"{name:<20} | {score:<10.2f} | {grade:<8}")
        total_score += score

        # Track highest scorer
        if highest_student is None or score > students[highest_student]:
            highest_student = name

        # Track lowest scorer
        if lowest_student is None or score < students[lowest_student]:
            lowest_student = name

    # Calculate statistics
    class_average = total_score / len(students)
    average_grade = calculate_grade(class_average)

    # Print statistics section
    print("=" * 45)
    print(f"{'Class Average':<20} | {class_average:<10.2f} | {average_grade:<8}")
    print("-" * 45)
    print(
        f"Highest Performer:    {highest_student} ({students[highest_student]:.2f})"
    )
    print(
        f"Lowest Performer:     {lowest_student} ({students[lowest_student]:.2f})"
    )
    print("=" * 45)


if __name__ == "__main__":
    main()

