# =========================================================
# PROGRAM: Student Record Management System
# AUTHOR: Kamara Mohamed S.
# DESCRIPTION: A simple program to manage student grades
# =========================================================

# Global list to store our data
# Each student is saved as [Name, Score, Grade]
students_data = []

# Constant for the passing mark
PASS_MARK = 50


# This function just prints the menu options for the user
def display_menu():
    print("\n===== LIMKOKWING UNIVERSITY STUDENT SYSTEM =====")
    print("1. Add a New Student")
    print("2. View All Student Records")
    print("3. Exit the Program")
    print("=====================================")


# Function to figure out the grade based on the score
# We use standard university grading logic here
def calculate_grade(score):
    # Check for an A
    if score >= 80:
        return "A"
    # Check for a B
    elif score >= 70:
        return "B"
    # Check for a C
    elif score >= 60:
        return "C"
    # Check for a D
    elif score >= 50:
        return "D"
    # Anything else is a fail
    else:
        return "F"


# Function to handle adding a student to the list
def add_student():
    print("\n--- Registering New Student ---")

    # Get the student's name
    name = input("Enter student's full name: ")

    # We use a loop here to make sure the score is valid
    while True:
        try:
            # Converting input to a float for math calculations
            mark = float(input("Enter student's mark (0-100): "))

            # Making sure the mark is within the correct range
            if mark >= 0 and mark <= 100:
                # If valid, break the loop
                break
            else:
                print("Error: Please enter a score between 0 and 100.")
        except ValueError:
            # This catches if the user types letters instead of numbers
            print("Invalid input! Please enter a number for the mark.")

    # Get the grade by calling our calculation function
    final_grade = calculate_grade(mark)

    # Create a small list for this specific student
    # In this simple system, the average is just the single mark entered
    new_record = [name, mark, final_grade]

    # Add this record to our main global list
    students_data.append(new_record)
    print("Student added successfully!")


# Function to show everything stored in our list
def display_students():
    # First, check if the list is empty
    if len(students_data) == 0:
        print("\nNo records found. The list is empty!")
    else:
        print("\n--- Displaying All Records ---")
        # Header for our table
        print(f"{'Name':<20} {'Score':<10} {'Grade':<5}")
        print("-" * 40)

        # Loop through the big list to find each student
        for student in students_data:
            # Accessing data by index: 0 is Name, 1 is Mark, 2 is Grade
            s_name = student[0]
            s_mark = student[1]
            s_grade = student[2]

            # Print the data in a clean format
            print(f"{s_name:<20} {s_mark:<10.2f} {s_grade:<5}")


# Main function where the program actually starts
def main():
    # Variable to control the main loop
    keep_running = True

    print("Welcome to the Student Management System")

    # This loop keeps the program running until the user wants to quit
    while keep_running:
        display_menu()

        user_choice = input("Select an option (1-3): ")

        # Using if-elif-else to handle menu navigation
        if user_choice == '1':
            add_student()
        elif user_choice == '2':
            display_students()
        elif user_choice == '3':
            # Stop the loop and exit
            print("Thank you for using the system. Goodbye!")
            keep_running = False
        else:
            # Handle any input that isn't 1, 2, or 3
            print("Invalid selection. Please try again.")


# Call the main function to run the script
if __name__ == "__main__":
    main()