def add_subject(subjects):
    """Add a new subject and study hours to the study plan."""
    print("\n--- Add Subject ---")

    name = input("Enter subject name: ").strip()

    while not name:
        print("Subject name cannot be empty.")
        name = input("Enter subject name: ").strip()

    while True:
        try:
            hours = float(input(f"How many hours do you want to study {name}? "))

            if hours < 0:
                print("Hours cannot be negative. Please try again.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    subjects.append({
        "name": name,
        "hours": hours
    })

    print(f"{name} has been added successfully!")


def display_plan(subjects):
    """Display all subjects and calculate total study hours."""
    print("\n" + "=" * 40)
    print("          YOUR STUDY PLAN")
    print("=" * 40)

    if not subjects:
        print("Your study plan is empty.")
        return

    total_hours = 0

    for number, subject in enumerate(subjects, start=1):
        print(
            f"{number}. {subject['name']:<20} "
            f"{subject['hours']:.1f} hour(s)"
        )
        total_hours += subject["hours"]

    print("-" * 40)
    print(f"Total study hours: {total_hours:.1f}")

    if total_hours < 2:
        print("Recommendation: Try to add more study time.")
    elif total_hours <= 5:
        print("Recommendation: Great! You have a balanced plan.")
    else:
        print("Recommendation: Excellent effort! Remember to take breaks.")

    print("=" * 40)


def remove_subject(subjects):
    """Remove a subject from the study plan."""
    if not subjects:
        print("\nThere are no subjects to remove.")
        return

    display_plan(subjects)

    try:
        number = int(input("\nEnter the subject number to remove: "))

        if 1 <= number <= len(subjects):
            removed = subjects.pop(number - 1)
            print(f"{removed['name']} has been removed.")
        else:
            print("Invalid subject number.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    """Run the Study Buddy application."""
    subjects = []

    print("=" * 40)
    print("       WELCOME TO STUDY BUDDY!")
    print("        Smart Study Planner")
    print("=" * 40)

    while True:
        print("\nMENU")
        print("1. Add a subject")
        print("2. View study plan")
        print("3. Remove a subject")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            add_subject(subjects)

        elif choice == "2":
            display_plan(subjects)

        elif choice == "3":
            remove_subject(subjects)

        elif choice == "4":
            print("\nThank you for using Study Buddy!")
            print("Good luck with your studies! 📚")
            break

        else:
            print("Invalid choice. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
