"""
Student Scholarship Eligibility System
Topic: Conditional statements (if, elif, else)

Checks whether a student qualifies for a university scholarship based on
marks, attendance and monthly family income.
"""

# Eligibility rules (kept as constants so they are easy to change)
MIN_MARKS = 80
MIN_ATTENDANCE = 85
MAX_INCOME = 50000
FULL_SCHOLARSHIP_MARKS = 90


def get_name():
    """Ask for the name until a non-empty value is entered."""
    while True:
        name = input("Enter student name: ").strip()
        if name == "":
            print("  Error: name cannot be empty. Try again.")
        else:
            return name


def get_number(prompt, minimum=None, maximum=None):
    """Ask for a number and re-ask until it is numeric and inside the range."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Error: please enter a valid number.")
            continue

        if minimum is not None and value < minimum:
            print(f"  Error: value cannot be less than {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Error: value cannot be more than {maximum}.")
        else:
            return value


def main():
    print("=" * 50)
    print("   STUDENT SCHOLARSHIP ELIGIBILITY SYSTEM")
    print("=" * 50)

    # ---- Input with validation ----
    name = get_name()
    marks = get_number("Enter marks (%) [0-100]: ", 0, 100)
    attendance = get_number("Enter attendance (%) [0-100]: ", 0, 100)
    income = get_number("Enter monthly family income (Rs.): ", minimum=0)

    # ---- Eligibility check: collect every reason for failure ----
    reasons = []
    if marks < MIN_MARKS:
        reasons.append(f"Marks {marks:.1f}% are below the required {MIN_MARKS}%.")
    if attendance < MIN_ATTENDANCE:
        reasons.append(
            f"Attendance {attendance:.1f}% is below the required {MIN_ATTENDANCE}%."
        )
    if income > MAX_INCOME:
        reasons.append(
            f"Family income Rs. {income:,.0f} is above the limit of Rs. {MAX_INCOME:,}."
        )

    # ---- Decide result ----
    if len(reasons) == 0:
        status = "ELIGIBLE"
        if marks >= FULL_SCHOLARSHIP_MARKS:
            scholarship = "Full Scholarship"
        elif marks >= MIN_MARKS:  # 80-89
            scholarship = "Partial Scholarship"
        else:
            scholarship = "None"  # unreachable, kept as a safe default
    else:
        status = "NOT ELIGIBLE"
        scholarship = "None"

    # ---- Report ----
    print("\n" + "=" * 50)
    print("        SCHOLARSHIP EVALUATION REPORT")
    print("=" * 50)
    print(f"Student Name      : {name}")
    print(f"Marks             : {marks:.1f}%")
    print(f"Attendance        : {attendance:.1f}%")
    print(f"Monthly Income    : Rs. {income:,.0f}")
    print("-" * 50)
    print(f"Status            : {status}")
    print(f"Scholarship       : {scholarship}")
    if reasons:
        print("Reason(s):")
        for number, reason in enumerate(reasons, start=1):
            print(f"  {number}. {reason}")
    print("=" * 50)


if __name__ == "__main__":
    main()
