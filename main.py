# -----------------------------------------------------------
# Name: Bramesh Patel
# Date: 05/08/2026
# File: main.py
# Description:
# This file runs the Course Schedule Trees
# project program.
#
# The program allows the user to:
# - Load course data
# - Choose BST or AVL tree storage
# - Search course information
# - Display tree height
# -----------------------------------------------------------

from schedule import Schedule


def display_menu():
    """
    Displays the program menu.
    """

    print("\n========== Course Schedule Trees ==========")
    print("1. Display Full Schedule")
    print("2. Search by Subject")
    print("3. Search by Subject and Catalog")
    print("4. Search by Instructor Last Name")
    print("5. Display Tree Height")
    print("6. Quit")
    print("===========================================")


def main():
    """
    Main program function.
    """

    print("\nChoose Tree Type:")
    print("1. BST")
    print("2. AVL")

    tree_choice = input("\nEnter choice: ")

    # Create selected tree structure
    if tree_choice == "2":
        schedule = Schedule("avl")
        tree_name = "AVL Tree"
    else:
        schedule = Schedule("bst")
        tree_name = "BST"

    print(f"\nUsing {tree_name} storage.")

    filename = "courses_2023.csv"

    # Load CSV data
    schedule.load_data(filename)

    # Menu loop
    while True:

        display_menu()

        choice = input("\nEnter your choice: ")

        # Display full schedule
        if choice == "1":

            print("\n----- FULL SCHEDULE -----\n")

            schedule.print_schedule()

        # Search by subject
        elif choice == "2":

            subject = input(
                "\nEnter subject (example: CSC): "
            )

            results = schedule.find_by_subject(subject)

            if results:

                print(
                    f"\nCourses found for "
                    f"subject: {subject}\n"
                )

                schedule.print_schedule(results)

            else:
                print("\nNo matching courses found.")

        # Search by subject and catalog
        elif choice == "3":

            subject = input("\nEnter subject: ")

            catalog = input("Enter catalog number: ")

            results = schedule.find_by_subject_catalog(
                subject,
                catalog
            )

            if results:

                print(
                    f"\nCourses found for "
                    f"{subject} {catalog}\n"
                )

                schedule.print_schedule(results)

            else:
                print("\nNo matching courses found.")

        # Search by instructor
        elif choice == "4":

            last_name = input(
                "\nEnter instructor last name: "
            )

            results = schedule.find_by_instructor_last_name(
                last_name
            )

            if results:

                print(
                    f"\nCourses found for instructor: "
                    f"{last_name}\n"
                )

                schedule.print_schedule(results)

            else:
                print("\nNo matching courses found.")

        # Display tree height
        elif choice == "5":

            height = schedule.get_tree_height()

            print(
                f"\nCurrent {tree_name} Height: "
                f"{height}"
            )

        # Quit program
        elif choice == "6":

            print("\nExiting program... Goodbye!")

            break

        # Invalid menu option
        else:

            print("\nInvalid choice. Please try again.")


# Run program
main()